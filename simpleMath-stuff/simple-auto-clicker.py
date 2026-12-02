# Automatic right-mouse clicker, intended for .bat file usage
# due to no infinite loop protection.
import time
import pydirectinput as pydir


def auto_click():
    running = True

    while running:

        time.sleep(330)

        pydir.rightClick(544, 783) # x y coordinates


if __name__ == "__main__":
    auto_click()
