
import os
from flask import Flask, send_file, abort
from flask_socketio import SocketIO, emit

# ── App setup ──────────────────────────────────────────────
# equivalent to:
# var app = require('http').createServer(handler)
# var io  = require('socket.io')(app)
app    = Flask(__name__)
io     = SocketIO(app, cors_allowed_origins="*")

STORAGE_DIR = "1/"   # same folder used in Node.js version

# ── HTTP handler ───────────────────────────────────────────
# equivalent to:
# function handler(req, res) { fs.readFile('index.html' ...) }
@app.route("/")
def handler():
    try:
        return send_file("index.html")
    except FileNotFoundError:
        abort(500, "Error loading index.html")

# ── Socket events ──────────────────────────────────────────
@io.on("connect")
def on_connect():
    # console.log('a user connected')
    print("A user connected")

@io.on("disconnect")
def on_disconnect():
    # console.log('user disconnected')
    print("User disconnected")

@io.on("error")
def on_error(err):
    # console.log("Error: " + err)
    print(f"Error: {err}")

# socket.on('SendFile', function(name, binaryData) {
#   fs.writeFile(name, binaryData, ...)
# })
@io.on("SendFile")
def on_send_file(name, binary_data):
    try:
        # write the file bytes to disk, same as fs.writeFile()
        raw = bytes(binary_data) if not isinstance(binary_data, bytes) else binary_data
        with open(name, "wb") as f:
            f.write(raw)
        emit("SuccessReceive")
    except Exception as e:
        emit("Error", f"Error saving file to server: {e}")

# socket.on('GetFiles', function(data) { ReadAndSendFile(data) })
@io.on("GetFiles")
def on_get_files(filenames: list):
    read_and_send_files(filenames)

# socket.on('GetFolders', function() { GetFolderList() })
@io.on("GetFolders")
def on_get_folders(data=None):
    get_folder_list()

# ── Helper: read files and send back ──────────────────────
# function ReadAndSendFile(filenames) { ... }
def read_and_send_files(filenames: list):
    data_arr = []
    for name in filenames:
        path = os.path.join(STORAGE_DIR, name)
        try:
            with open(path, "rb") as f:
                data_arr.append(f.read())
        except Exception:
            print(f"Error reading file: {name}")
            data_arr.append(b"")   # empty bytes, same as data[cnt] = ""

    print(f"Sending data. File count: {len(data_arr)}")
    # g_socket.emit("ReceiveFile", [filenames.length, filenames, data_arr])
    emit("ReceiveFile", [len(filenames), filenames, data_arr])

# ── Helper: list files in storage folder ──────────────────
# function GetFolderList() { fs.readdir("1/", ...) }
def get_folder_list():
    try:
        files = os.listdir(STORAGE_DIR)
        # g_socket.emit("FolderList", data)
        emit("FolderList", files)
    except Exception as e:
        print(f"Error reading folder: {e}")

# ── Entry point ────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(STORAGE_DIR, exist_ok=True)
    # app.listen(3000)
    io.run(app, host="0.0.0.0", port=5000)