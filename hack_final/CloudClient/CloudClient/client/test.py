print("step 1 - starting")
import socketio
print("step 2 - socketio imported")

sio = socketio.Client()
print("step 3 - client created")

@sio.event
def connect():
    print("step 4 - connected!")

try:
    sio.connect("http://127.0.0.1:5000")
    print("step 5 - connect called")
    input("Press Enter to exit...")
except Exception as e:
    print(f"ERROR: {e}")
    input("Press Enter to exit...")