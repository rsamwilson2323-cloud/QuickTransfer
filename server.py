#!/usr/bin/env python3
"""QUICK TRANSFER - local Wi-Fi file sharing server."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
import socket, secrets, json, time, mimetypes, html, sys

ROOT = Path(__file__).resolve().parent
INBOX = Path.home() / "Downloads" / "QuickTransfer"
INBOX.mkdir(parents=True, exist_ok=True)
PORT = 8765
TOKEN = secrets.token_urlsafe(18)
MAX_UPLOAD = 4 * 1024 * 1024 * 1024  # 4 GB

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        try:
            for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
                ip = info[4][0]
                if not ip.startswith("127."):
                    return ip
        except OSError:
            pass
        return "127.0.0.1"
    finally:
        s.close()

IP = local_ip()
SHARE_URL = f"http://{IP}:{PORT}/?token={TOKEN}&device=phone"

class Handler(BaseHTTPRequestHandler):
    server_version = "QuickTransfer/1.0"
    def log_message(self, fmt, *args):
        print("[HTTP]", fmt % args)

    def authorized(self):
        supplied = self.headers.get("X-Transfer-Token", "")
        if not supplied:
            supplied = parse_qs(urlparse(self.path).query).get("token", [""])[0]
        return secrets.compare_digest(supplied, TOKEN)

    def send_bytes(self, code, data, content_type="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            data = (ROOT / "index.html").read_bytes()
            self.send_bytes(200, data, "text/html; charset=utf-8")
            return
        if parsed.path == "/qr.svg":
            if not self.authorized():
                self.send_error(403, "Invalid session link"); return
            try:
                import qrcode
                import qrcode.image.svg
                qr = qrcode.QRCode(box_size=8, border=3)
                qr.add_data(SHARE_URL); qr.make(fit=True)
                img = qr.make_image(image_factory=qrcode.image.svg.SvgPathImage)
                import io
                buf = io.BytesIO(); img.save(buf)
                self.send_bytes(200, buf.getvalue(), "image/svg+xml")
            except Exception as e:
                self.send_error(500, "QR generation failed: " + str(e))
            return
        if parsed.path.startswith("/api/") and not self.authorized():
            self.send_error(403, "Invalid session token"); return
        if parsed.path == "/api/info":
            body = json.dumps({"url": SHARE_URL, "ip": IP, "port": PORT}).encode()
            self.send_bytes(200, body); return
        if parsed.path == "/api/files":
            files = []
            for p in INBOX.iterdir():
                if p.is_file() and not p.name.startswith("."):
                    st = p.stat()
                    files.append({"name": p.name, "size": st.st_size, "time": st.st_mtime})
            files.sort(key=lambda x: x["time"], reverse=True)
            self.send_bytes(200, json.dumps({"files": files}).encode()); return
        if parsed.path == "/download":
            if not self.authorized():
                self.send_error(403, "Invalid session token"); return
            name = unquote(parse_qs(parsed.query).get("name", [""])[0])
            safe = Path(name).name
            target = INBOX / safe
            if not safe or not target.is_file():
                self.send_error(404, "File not found"); return
            size = target.stat().st_size
            self.send_response(200)
            self.send_header("Content-Type", mimetypes.guess_type(safe)[0] or "application/octet-stream")
            self.send_header("Content-Length", str(size))
            self.send_header("Content-Disposition", "attachment; filename*=UTF-8''" + __import__("urllib.parse").parse.quote(safe))
            self.end_headers()
            with target.open("rb") as f:
                while chunk := f.read(1024 * 1024):
                    self.wfile.write(chunk)
            return
        self.send_error(404, "Not found")

    def do_POST(self):
        if not self.authorized():
            self.send_error(403, "Invalid session token"); return
        if urlparse(self.path).path != "/api/upload":
            self.send_error(404, "Not found"); return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400, "Invalid content length"); return
        if length <= 0 or length > MAX_UPLOAD:
            self.send_error(413, "File is empty or exceeds the 4 GB limit"); return
        name = unquote(self.headers.get("X-File-Name", "received_file"))
        name = Path(name.replace("\\", "/")).name.strip()
        if not name or name in (".", ".."):
            name = "received_file"
        # Avoid overwriting an existing file.
        target = INBOX / name
        stem, suffix, counter = target.stem, target.suffix, 1
        while target.exists():
            target = INBOX / f"{stem} ({counter}){suffix}"
            counter += 1
        remaining = length
        try:
            with target.open("xb") as out:
                while remaining:
                    chunk = self.rfile.read(min(1024 * 1024, remaining))
                    if not chunk:
                        raise ConnectionError("Upload ended unexpectedly")
                    out.write(chunk)
                    remaining -= len(chunk)
            print(f"[RECEIVED] {target.name} ({length:,} bytes)")
            self.send_bytes(200, json.dumps({"ok": True, "name": target.name}).encode())
        except Exception as e:
            try:
                target.unlink(missing_ok=True)
            except Exception:
                pass
            self.send_error(500, "Upload failed: " + str(e))

def main():
    print("\n" + "=" * 58)
    print("                 QUICK TRANSFER")
    print("             SAME-WI-FI FILE SHARING")
    print("=" * 58)
    try:
        import qrcode  # noqa
    except ImportError:
        print("\nInstalling the small QR-code dependency (first run only)...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "qrcode"])
    httpd = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    httpd.daemon_threads = True
    print("\n[ONLINE] Scan this QR code with your phone:\n")
    try:
        import qrcode
        qr = qrcode.QRCode(border=1)
        qr.add_data(SHARE_URL); qr.make(fit=True)
        qr.print_ascii(invert=True)
    except Exception:
        pass
    print("\nPhone / other device URL:")
    print("  " + SHARE_URL)
    print("\nFiles are saved to:")
    print("  " + str(INBOX))
    print("\nKeep this window open. Press CTRL+C to stop.")
    print("If Windows Firewall asks, allow access on Private networks only.\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Quick Transfer...")
    finally:
        httpd.server_close()

if __name__ == "__main__":
    main()
