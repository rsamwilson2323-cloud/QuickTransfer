# ⚡ QUICK TRANSFER — WI-FI FILE SHARING

> **Scan. Connect. Transfer. No cables. No cloud. Just Wi-Fi.**

> Transfer files between laptops, smartphones and other devices using a QR-code connection over the same local Wi-Fi network.

> A lightweight browser-based file-sharing application built using HTML, CSS, JavaScript and Python. Connect devices through a QR code and transfer files directly over your local network without requiring cloud storage or an external file-sharing service.

---

## ✨ Features

### 📱 QR Code Device Connection

Connect devices quickly without manually entering IP addresses:

- Automatically generate a QR code for device connection.
- Scan the QR code using a smartphone camera.
- Automatically open the transfer interface on the connected device.
- Generate a local network sharing URL.
- Copy the connection URL to the clipboard.
- Connect laptops, smartphones and other devices.
- Secure the sharing session using a randomly generated session token.

### 📡 Same Wi-Fi File Transfer

Transfer files directly between devices connected to the same network:

- Laptop-to-phone file transfer.
- Phone-to-laptop file transfer.
- Laptop-to-laptop file transfer.
- Support for multiple connected devices.
- Direct local network communication.
- No cloud storage required.
- No external file-sharing platform required.
- No Bluetooth connection required.

### 📂 File Upload

Send files from your device through the browser:

- Upload files from your computer or smartphone.
- Support multiple file selection.
- Drag-and-drop file uploading.
- Upload photos, videos, documents and ZIP archives.
- Display file transfer progress.
- Show upload percentage.
- Display the name of the currently uploading file.
- Support large file uploads up to the configured server limit.

### 📥 File Download and Receiving

Receive and download files through the shared interface:

- Display uploaded files in a shared inbox.
- Download files directly to the connected device.
- Display file names and sizes.
- Show upload timestamps.
- Automatically refresh the shared file list.
- Preserve the original file extension.
- Prevent existing files from being overwritten.
- Automatically generate alternative filenames when duplicates exist.

### 📊 Transfer Monitoring

Monitor file-sharing activity:

- Upload progress percentage.
- File size information.
- Transfer status notifications.
- Shared inbox updates.
- Connected session information.
- Automatic file-list refreshing.
- Local server status.

### 🎨 Interface and User Experience

- Modern dark-themed interface.
- Premium glassmorphism-inspired design.
- Cyan and purple gradient accents.
- Responsive desktop and mobile layout.
- QR-code connection panel.
- Drag-and-drop upload area.
- Interactive file-sharing interface.
- Clean file management section.
- Simple and accessible controls.

---

## 📂 Project Structure

```text
QuickTransfer/
│
├── QuickTransfer.bat    ← Windows application launcher
├── index.html           ← Complete web interface
├── server.py            ← Python Wi-Fi transfer server
├── README.md            ← GitHub documentation
└── LICENSE              ← Project license
```

### Project Components

**index.html**

Contains the frontend application:

- HTML interface structure
- CSS styling
- JavaScript application logic
- QR-code display
- File selection and drag-and-drop
- Upload progress monitoring
- Shared inbox
- File download functionality
- API communication

**server.py**

Handles the local file-transfer infrastructure:

- Local IP address detection
- HTTP server initialization
- QR-code generation
- Device connection handling
- Session token validation
- File upload processing
- File download processing
- Duplicate filename protection
- Shared inbox management

**QuickTransfer.bat**

Provides a Windows launcher for starting the application.

**README.md**

Contains project documentation, installation instructions and usage guidelines.

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/rsamwilson2323-cloud/QuickTransfer.git
```

### 2️⃣ Open the Project Folder

```bash
cd QuickTransfer
```

### 3️⃣ Install Python

Install Python 3 and ensure that it is available through your system PATH.

Check the installation:

```bash
python --version
```

### 4️⃣ Start QUICK TRANSFER

Run the Python server:

```bash
python server.py
```

Alternatively, use the Windows launcher if configured:

```text
QuickTransfer.bat
```

The server starts and displays the QR code and local connection address.

### 5️⃣ Connect Your Devices

1. Connect your laptop and smartphone to the same Wi-Fi network.
2. Start QUICK TRANSFER on your laptop.
3. Scan the displayed QR code using your smartphone.
4. Open the generated local connection link.
5. Start transferring files between your devices.

---

## 📦 Requirements

```text
HTML5             Application structure
CSS3              Interface styling
JavaScript        Frontend functionality
Python 3          Local HTTP server
HTTP Server       Device communication
QR Code           Device connection
Local Wi-Fi       Network communication
Modern Browser    Chrome, Edge, Firefox, etc.
```

### Dependencies

- Python 3
- Python `qrcode` package

The QR-code package is installed automatically on the first server launch if it is missing.

No Node.js or npm installation is required.

---

## 🚀 Live Demo

QUICK TRANSFER is designed to operate through a local network server.

**GitHub Repository:**

https://github.com/rsamwilson2323-cloud/QuickTransfer

**Application Source:**

https://github.com/rsamwilson2323-cloud/QuickTransfer/blob/main/index.html

**Backend Source:**

https://github.com/rsamwilson2323-cloud/QuickTransfer/blob/main/server.py

**Important:** GitHub Pages can host static frontend files, but it cannot run the Python transfer server. The application must be started on a device accessible through the same local network.

---

## ▶️ Usage

### 📡 1. Start the Application

1. Clone or download the repository.
2. Open the project folder.
3. Start the application using `python server.py` or the configured Windows launcher.
4. Wait for the local server to initialize.
5. Keep the terminal window open.

### 📱 2. Connect Another Device

1. Make sure both devices are connected to the same Wi-Fi.
2. Locate the QR code displayed by QUICK TRANSFER.
3. Open your smartphone camera.
4. Scan the QR code.
5. Open the generated connection URL.
6. Wait for the transfer interface to load.

### 📤 3. Send Files

1. Open QUICK TRANSFER on your device.
2. Select **Choose files**.
3. Select one or multiple files.
4. Alternatively, drag and drop files into the upload area.
5. Monitor the upload progress.
6. Wait for the upload to complete.

### 📥 4. Receive Files

1. Upload files from another connected device.
2. Open the shared inbox.
3. Locate the uploaded file.
4. Click **Download**.
5. Save the file to your device.

### 📁 5. Locate Received Files

Files received by the laptop are automatically saved in:

```text
Downloads/
└── QuickTransfer/
    ├── image.jpg
    ├── video.mp4
    ├── document.pdf
    └── archive.zip
```

---

## 🧠 How QUICK TRANSFER Works

QUICK TRANSFER uses a local HTTP server to establish communication between devices.

The laptop acts as the host, while other devices connect using the generated QR-code URL.

### Connection Architecture

```text
              QUICK TRANSFER
                     |
                     v
              Python Server
                     |
                     v
             Local IP Detection
                     |
                     v
              QR Code Creation
                     |
                     v
              Scan Using Phone
                     |
                     v
             Browser Connection
                     |
                     v
             Same Wi-Fi Network
                     |
             +-------+-------+
             |               |
             v               v
          Upload           Download
             |               |
             v               v
          Laptop          Smartphone
             |               |
             +-------+-------+
                     |
                     v
                Shared Inbox
```

### File Transfer Process

| Operation | Description |
|---|---|
| IP Detection | Identifies the host device's local IPv4 address |
| QR Generation | Creates a QR code containing the connection URL |
| Device Connection | Opens the application through the local network |
| Authentication | Validates the session token |
| File Upload | Transfers file data through HTTP POST |
| File Storage | Saves received files in the shared inbox |
| File Download | Provides uploaded files to connected devices |
| Duplicate Protection | Prevents existing files from being overwritten |

---

## 🛠️ Key Technical Details

| Feature | Implementation |
|---|---|
| Frontend | HTML5 |
| Styling | CSS3 |
| Application Logic | Vanilla JavaScript |
| Backend | Python 3 |
| HTTP Server | Python ThreadingHTTPServer |
| Communication | HTTP |
| Device Discovery | Local IPv4 detection |
| Device Connection | QR Code |
| QR Generation | Python qrcode |
| File Upload | HTTP POST |
| File Download | HTTP GET |
| File Transfer | Binary streaming |
| Progress Monitoring | XMLHttpRequest |
| File Storage | Local filesystem |
| Authentication | Random session token |
| Database | Not required |
| Cloud Storage | Not required |
| Network | Local Wi-Fi |

---

## 📌 Important Notes

- Both devices must be connected to the same Wi-Fi network.
- An active internet connection is not required for local file transfers after the initial dependency installation.
- The laptop hosting QUICK TRANSFER must remain powered on.
- The Python server must remain running during transfers.
- Some guest Wi-Fi networks prevent communication between connected devices.
- Windows Firewall may require permission for Python to communicate over private networks.
- Received files are stored in the laptop's Downloads/QuickTransfer folder.
- The configured maximum upload size is 4 GB per file.
- The application uses a session token to restrict access to the sharing session.
- The application uses HTTP rather than HTTPS, so it should be used on trusted local networks.
- Anyone with access to the sharing link and network may be able to access the session.
- File-transfer performance depends on Wi-Fi speed, network quality and device capabilities.

---

## 🚀 Future Improvements

- 📱 Automatic connected-device identification.
- 🔄 Real-time device connection status.
- 📁 Folder transfer support.
- 📦 Multiple-file ZIP downloads.
- 📊 Detailed transfer speed monitoring.
- ⏸️ Pause and resume file transfers.
- 🔐 Stronger device authentication.
- 🔒 Encrypted file-transfer communication.
- 📡 Automatic device discovery.
- 🖥️ Desktop application version.
- 📱 Progressive Web App support.
- 📋 Transfer history.
- 🗑️ Shared inbox file management.
- 🔔 Transfer completion notifications.
- 🎨 Additional interface customization.
- 🔗 Temporary sharing sessions.

---

## ⚠️ Disclaimer

QUICK TRANSFER is intended for educational, personal and local-network file-sharing purposes.

The application demonstrates how devices can communicate and exchange files through a local HTTP server using a shared Wi-Fi network.

It does not require cloud storage or an external file-sharing platform.

**QUICK TRANSFER is a local-network file-sharing application, not an internet-based cloud storage service.**

Users should only share files with trusted devices and networks. The current implementation uses HTTP and should not be exposed directly to untrusted networks.

---

## 👨‍💻 Author

**Sam Wilson**

🌐 GitHub: https://github.com/rsamwilson2323-cloud

💼 LinkedIn: https://www.linkedin.com/in/sam-wilson-14b554385

---

## 📜 License

This project is distributed under the license provided in the repository's LICENSE file.

---

<div align="center">

### ⚡ QUICK TRANSFER

**Scan. Connect. Transfer.**

*Built with HTML, CSS, JavaScript and Python.*

</div>
