# CloudClient — File Transfer over Socket.IO

A real-time file upload/download system built with Python and Socket.IO.

---

## Project Structure

```
CloudClient/
│
├── server/
│   ├── server.py          # Flask + Socket.IO server
│   └── 1/                 # File storage folder (auto-created)
│       ├── test1.txt
│       └── test2.txt
│
└── client/
    └── client_cloud.py    # Terminal client with GUI file dialogs
```

---

## Requirements

### Python version
```
Python 3.8+
```

### Server dependencies
```bash
pip install flask flask-socketio gevent gevent-websocket
```

### Client dependencies
```bash
pip install python-socketio[client]
```

> `tkinter` is included with Python by default on Windows and macOS.
> On Linux run: `sudo apt install python3-tk`

---

## Setup & Running

### Step 1 — Start the server

Open Terminal 1:
```powershell
cd F:\your\path\CloudClient\server
python server.py
```

Wait until you see:
```
Server running on http://0.0.0.0:5000
```

### Step 2 — Start the client

Open Terminal 2:
```powershell
cd F:\your\path\CloudClient\client
python client_cloud.py
```

You should see:
```
╔══════════════════════════╗
║   Connected to server!   ║
╚══════════════════════════╝

Commands: upload | download | quit
```

---

## Usage

### Download files from server
```
> download
```
1. A folder dialog opens — choose where to save files on your machine
2. The server sends its file list:
```
File-List has been loaded:
  test1.txt (0)
  test2.txt (1)
```
3. Type the numbers of the files you want (no spaces):
```
> 01
```
Files are downloaded and saved to your chosen folder.

### Upload a file to server
```
> upload
```
A file dialog opens. Select any `.txt`, `.png`, `.jpg`, or `.jpeg` file.
The file is sent and saved into the server's `1/` folder.

### Quit
```
> quit
```
Disconnects from the server and exits.

---

## Socket.IO Events Reference

| Event | Direction | Payload | Description |
|---|---|---|---|
| `SendFile` | Client → Server | `name, bytes` | Upload a file to the server |
| `SuccessReceive` | Server → Client | — | Server confirms file was saved |
| `GetFolders` | Client → Server | — | Request list of files on server |
| `FolderList` | Server → Client | `[filenames]` | Server sends back file list |
| `GetFiles` | Client → Server | `[filenames]` | Request specific files by name |
| `ReceiveFile` | Server → Client | `[count, names, bytes]` | Server sends file data |
| `Error` | Server → Client | `message` | Server reports an error |

---

## Output Colors

| Color | Meaning |
|---|---|
| 🟢 Green | Success — file saved or received |
| 🔴 Red | Error — file not found or write failed |
| 🔵 Blue | Notice — waiting for server response |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Port already in use` | Change port to `5000` in both `server.py` and `client_cloud.py` |
| `MonkeyPatchWarning` | Make sure `monkey.patch_all()` is the first 2 lines in `server.py` |
| `Cannot find path` | Make sure you `cd` into the correct folder before running |
| `No module named flask` | Run `pip install flask flask-socketio gevent gevent-websocket` |
| `1/ folder missing` | It is auto-created on server startup — just run `server.py` |

---

## Notes

- Start the **server before the client** — the client will fail to connect otherwise
- The `1/` folder is the server's storage — add any files there to make them downloadable
- Only `.txt`, `.png`, `.jpg`, `.jpeg` files are supported for upload
- Both server and client must use the **same port number**

---

## License

MIT
