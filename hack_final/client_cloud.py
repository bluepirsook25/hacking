import os
import threading
import socketio
from enum import IntEnum

# ── Enums ──────────────────────────────────────────────────
class Choices(IntEnum):
    UPLOAD   = 1
    DOWNLOAD = 2

class MessageType(IntEnum):
    ERROR   = 0
    SUCCESS = 1
    NOTICE  = 2

# ── View ───────────────────────────────────────────────────
class View:
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    BLUE   = "\033[94m"
    WHITE  = "\033[97m"
    RESET  = "\033[0m"

    def draw_file_array(self, data: list):
        print(self.WHITE + "File-List has been loaded:")
        for i, file in enumerate(data):
            print(f"  {file} ({i})")
        print(self.RESET, end="")

    def draw_welcome(self):
        print("\n╔══════════════════════════╗")
        print("║   Connected to server!   ║")
        print("╚══════════════════════════╝")
        self.draw_choices()

    def draw_choices(self):
        print("\nCommands: upload | download | quit")

    def write_message(self, message: str, msg_type: MessageType):
        if msg_type == MessageType.ERROR:
            print(self.RED   + f"[ERROR]   {message}" + self.RESET)
        elif msg_type == MessageType.SUCCESS:
            print(self.GREEN + f"[SUCCESS] {message}" + self.RESET)
        elif msg_type == MessageType.NOTICE:
            print(self.BLUE  + f"[NOTICE]  {message}" + self.RESET)


# ── Client ─────────────────────────────────────────────────
class Client:
    def __init__(self, view: View):
        self._view         = view
        self._save_path    = ""
        self._files        = {}
        self._stop_event   = threading.Event()
        self._cur_callback = None
        self._sio          = socketio.Client(logger=False, engineio_logger=False)
        self._register_events()

    def _register_events(self):
        @self._sio.event
        def connect():
            self._view.draw_welcome()
            self._stop_event.set()

        @self._sio.on("FolderList")
        def on_folder_list(data):
            files = data if isinstance(data, list) else list(data)
            self._update_file_dict(files)
            self._view.draw_file_array(files)
            self._stop_event.set()

        @self._sio.on("ReceiveFile")
        def on_receive_file(data):
            count     = data[0]
            names     = data[1]
            file_data = data[2]
            for i in range(count):
                self._save_file(names[i], file_data[i])
            self._stop_event.set()

        @self._sio.on("SuccessReceive")
        def on_success():
            self._view.write_message(
                "Server saved file to storage", MessageType.SUCCESS
            )
            self._stop_event.set()

        @self._sio.on("Error")
        def on_error(message):
            self._view.write_message(str(message), MessageType.ERROR)

    def _save_file(self, name: str, data):
        try:
            raw = bytes(data) if not isinstance(data, bytes) else data
            if not raw:
                self._view.write_message(f"No data for: {name}", MessageType.ERROR)
                return
            dest = os.path.join(self._save_path, name)
            with open(dest, "wb") as f:
                f.write(raw)
            self._view.write_message(f"File saved: {name}", MessageType.SUCCESS)
        except Exception as ex:
            self._view.write_message(str(ex), MessageType.ERROR)

    def _open_file_dialog(self):
        try:
            import tkinter as tk
            from tkinter import filedialog
            root = tk.Tk()
            root.attributes('-topmost', True)
            root.withdraw()
            path = filedialog.askopenfilename(
                parent=root,
                initialdir=os.path.expanduser("~"),
                filetypes=[("Allowed files", "*.txt *.png *.jpg *.jpeg")]
            )
            root.destroy()
            if path:
                filename = os.path.basename(path)
                with open(path, "rb") as f:
                    data = f.read()
                self._sio.emit("SendFile", (filename, list(data)))
                self._view.write_message(
                    "Sent file to server. Waiting...", MessageType.NOTICE
                )
                self._wait()
            self._cur_callback = self._initial_choice
        except Exception as e:
            self._view.write_message(f"Upload error: {e}", MessageType.ERROR)
            self._cur_callback = self._initial_choice

    def _open_folder_dialog(self):
        try:
            import tkinter as tk
            from tkinter import filedialog
            root = tk.Tk()
            root.attributes('-topmost', True)
            root.withdraw()
            folder = filedialog.askdirectory(
                parent=root,
                title="Select folder to save files to"
            )
            root.destroy()
            if folder:
                self._save_path = folder
                self._sio.emit("GetFolders")
                self._wait()
                self._cur_callback = self._get_files
            else:
                self._cur_callback = self._initial_choice
        except Exception as e:
            self._view.write_message(f"Folder error: {e}", MessageType.ERROR)
            self._cur_callback = self._initial_choice

    def _initial_choice(self, choices: list):
        if choices[0] == Choices.DOWNLOAD:
            t = threading.Thread(target=self._open_folder_dialog, daemon=True)
            t.start()
            t.join()
        elif choices[0] == Choices.UPLOAD:
            t = threading.Thread(target=self._open_file_dialog, daemon=True)
            t.start()
            t.join()

    def _get_files(self, choices: list):
        filenames = []
        for idx in choices:
            if idx < len(self._files):
                filenames.append(self._files[idx])
            else:
                self._view.write_message("Number out of range!", MessageType.ERROR)
                self._cur_callback = self._get_files
                return
        self._sio.emit("GetFiles", filenames)
        self._view.write_message("Waiting for files...", MessageType.NOTICE)
        self._wait()
        self._view.draw_choices()
        self._cur_callback = self._initial_choice

    def _update_file_dict(self, files: list):
        self._files = {i: name for i, name in enumerate(files)}

    def _wait(self):
        self._stop_event.clear()
        self._stop_event.wait()

    def _to_int_array(self, text: str) -> list:
        result = []
        for ch in text:
            if not ch.isdigit():
                self._view.write_message(
                    "Please only enter numbers!", MessageType.ERROR
                )
                return []
            result.append(int(ch))
        return result

    def _ui_loop(self):
        while True:
            try:
                user_input = input().strip()
            except (EOFError, KeyboardInterrupt):
                break

            if user_input == "quit":
                self._sio.disconnect()
                break
            elif self._cur_callback == self._initial_choice:
                if user_input == "upload":
                    self._cur_callback([Choices.UPLOAD])
                elif user_input == "download":
                    self._cur_callback([Choices.DOWNLOAD])
                else:
                    self._view.write_message("Wrong command. Try again", MessageType.ERROR)
            elif self._cur_callback == self._get_files:
                int_arr = self._to_int_array(user_input)
                if int_arr:
                    self._cur_callback(int_arr)

    def init(self) -> threading.Event:
        self._sio.connect(SERVER)
        return self._stop_event

    def start_ui_loop(self):
        self._cur_callback = self._initial_choice
        self._ui_loop()


# ── Entry point ────────────────────────────────────────────
if __name__ == "__main__":
    SERVER = "http://127.0.0.1:5000"

    try:
        view   = View()
        client = Client(view)
        stop_event = client.init()
        stop_event.wait()
        client.start_ui_loop()
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
