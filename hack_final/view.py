class View:
    # ANSI color codes — equivalent to Console.ForegroundColor
    WHITE  = "\033[97m"
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    BLUE   = "\033[94m"
    GRAY   = "\033[37m"   # ResetForegroundColor → back to gray
    RESET  = "\033[0m"

    def draw_file_array(self, data: list):
        # Console.ForegroundColor = ConsoleColor.White
        print(self.WHITE + "File-List has been loaded:")
        for i, file in enumerate(data):
            print(f"{file} ({i})")
        self._reset_color()

    def draw_welcome(self):
        print("Usage:")
        print("  Type upload / download")
        print("  Type quit to exit")

    def draw_choices(self):
        print("Upload files (1)")
        print("Download files (2)")

    def write_message(self, message: str, msg_type: MessageType):
        if msg_type == MessageType.ERROR:
            print(self.RED   + f"Error: {message}")
        elif msg_type == MessageType.SUCCESS:
            print(self.GREEN + f"Success: {message}")
        elif msg_type == MessageType.NOTICE:
            print(self.BLUE  + f"Notice: {message}")
        self._reset_color()

    def _reset_color(self):
        # Console.ForegroundColor = ConsoleColor.Gray
        print(self.GRAY + self.RESET, end="")