# Simple mouse coordinate finder set in an infinite loop
# intended for .bat usage

from pynput import *

def get_cord(x, y):
    print(f"Mouse at : {x, y}")

with mouse.Listener(on_move=get_cord) as listen:
    listen.join()
