from gevent import monkey
monkey.patch_all()

import os
from flask import Flask, send_file, abort
from flask_socketio import SocketIO, emit

# ── App setup ──────────────────────────────────────────────
app = Flask(__name__)
io  = SocketIO(app, cors_allowed_origins="*", async_mode="gevent")

STORAGE_DIR = "1/"

# ── HTTP route ─────────────────────────────────────────────
@app.route("/")
def handler():
    return "Server is running!", 200

# ── Socket events ──────────────────────────────────────────
@io.on("connect")
def on_connect():
    print("A user connected")

@io.on("disconnect")
def on_disconnect():
    print("User disconnected")

@io.on("error")
def on_error(err):
    print(f"Error: {err}")

@io.on("SendFile")
def on_send_file(name, binary_data):
    try:
        raw = bytes(binary_data) if not isinstance(binary_data, bytes) else binary_data
        with open(os.path.join(STORAGE_DIR, name), "wb") as f:
            f.write(raw)
        emit("SuccessReceive")
    except Exception as e:
        emit("Error", f"Error saving file to server: {e}")

@io.on("GetFiles")
def on_get_files(filenames: list):
    read_and_send_files(filenames)

@io.on("GetFolders")
def on_get_folders(data=None):
    get_folder_list()

# ── Helpers ────────────────────────────────────────────────
def read_and_send_files(filenames: list):
    data_arr = []
    for name in filenames:
        path = os.path.join(STORAGE_DIR, name)
        try:
            with open(path, "rb") as f:
                data_arr.append(f.read())
        except Exception:
            print(f"Error reading file: {name}")
            data_arr.append(b"")
    print(f"Sending data. File count: {len(data_arr)}")
    emit("ReceiveFile", [len(filenames), filenames, data_arr])

def get_folder_list():
    try:
        files = os.listdir(STORAGE_DIR)
        emit("FolderList", files)
    except Exception as e:
        print(f"Error reading folder: {e}")

# ── Entry point ────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(STORAGE_DIR, exist_ok=True)
    print("Server running on http://0.0.0.0:5000")
    io.run(app, host="0.0.0.0", port=5000)
