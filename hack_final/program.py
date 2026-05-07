def init(self) -> threading.Event:
    self._register_events()
    self._sio.connect(SERVER)
    return self._stop_event          # caller waits on this

def start_ui_loop(self):
    self._cur_callback = self._initial_choice
    self._ui_loop()