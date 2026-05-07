# Hacking - Port Scanning & File Transfer Programs

A collection of interesting Python utilities for port scanning and real-time file transfer over Socket.IO.

---

## 📁 Repository Structure

```
hacking/
│
└── hack_final/                    # Main project directory
    ├── README.md                  # Detailed CloudClient documentation
    ├── main.py                    # Sample Python script
    ├── program.py                 # Simple port scanning utility
    ├── index.py                   # Flask + Socket.IO server (CloudClient)
    ├── client_cloud.py            # CloudClient terminal client
    ├── view.py                    # Utility functions for display
    ├── test.py                    # Test suite
    └── CloudClient/               # CloudClient source files
        └── (Server and client implementation files)
```

---

## 📋 File Overview

### Core Files

| File | Purpose | Language |
|------|---------|----------|
| **program.py** | Simple port scanner utility | Python |
| **index.py** | Flask + Socket.IO server for file transfer | Python |
| **client_cloud.py** | Terminal-based client for file upload/download | Python |
| **view.py** | Display and utility helper functions | Python |
| **test.py** | Test suite for the programs | Python |
| **main.py** | Sample/starter Python script | Python |

---

## 🚀 Quick Start

### 1. Port Scanner (program.py)
A simple utility for scanning ports on a target machine.

**Usage:**
```bash
python hack_final/program.py
```

### 2. CloudClient - Real-time File Transfer

#### Setup

**Install dependencies:**
```bash
# Server requirements
pip install flask flask-socketio gevent gevent-websocket

# Client requirements
pip install python-socketio[client]

# Linux only (for tkinter)
sudo apt install python3-tk
```

#### Running

**Terminal 1 - Start the server:**
```bash
cd hack_final
python index.py
```

Expected output:
```
A user connected
Server running on http://0.0.0.0:5000
```

**Terminal 2 - Start the client:**
```bash
cd hack_final
python client_cloud.py
```

Expected output:
```
╔══════════════════════════╗
║   Connected to server!   ║
╚══════════════════════════╝

Commands: upload | download | quit
```

#### Features

- **Upload files** - Send `.txt`, `.png`, `.jpg`, or `.jpeg` files to the server
- **Download files** - Retrieve files from the server storage with a visual interface
- **Real-time sync** - Uses Socket.IO for instant communication
- **Color-coded output** - 🟢 Green (success), 🔴 Red (error), 🔵 Blue (notice)

#### Commands

```
download    # Download files from server
upload      # Upload a file to server
quit        # Disconnect and exit
```

---

## 🔧 Technical Details

### Technologies Used
- **Python 3.8+** - Core language
- **Flask** - Web framework
- **Socket.IO** - Real-time bidirectional communication
- **Gevent** - Async networking
- **Tkinter** - GUI file dialogs

### Storage
- Server stores files in the `1/` directory (auto-created on startup)
- Supports multiple simultaneous file transfers
- CORS enabled for cross-origin requests

---

## 📝 Socket.IO Events

| Event | Direction | Purpose |
|-------|-----------|---------|
| `SendFile` | Client → Server | Upload file |
| `SuccessReceive` | Server → Client | Confirm upload |
| `GetFolders` | Client → Server | Request file list |
| `FolderList` | Server → Client | Send available files |
| `GetFiles` | Client → Server | Request specific files |
| `ReceiveFile` | Server → Client | Send file data |
| `Error` | Server → Client | Report errors |

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port already in use | Change port from 5000 to another available port |
| `No module named flask` | Run: `pip install flask flask-socketio gevent gevent-websocket` |
| `1/` folder missing | Auto-created on server startup |
| Client won't connect | Ensure server is running first |
| File dialog doesn't open | Install tkinter: `sudo apt install python3-tk` (Linux) |

---

## ⚡ Requirements

- **Python 3.8 or higher**
- pip package manager
- Terminal/Command Prompt access

---

## 📄 License

This project is available under the MIT License.

---

## 🎯 Notes

- **Always start the server before the client**
- The `1/` folder is the server's storage directory
- Only `.txt`, `.png`, `.jpg`, and `.jpeg` files are supported for upload
- Both server and client must use the same port number
- Monitor server output for connection logs and errors

---

**Created:** May 7, 2026  
**Language:** Python  
**Status:** Active Development
