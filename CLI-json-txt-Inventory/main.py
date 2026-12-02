# Files included are for Read-Only use. Some variables are hard-coded for personal local use and
# are not intended for production or distribution in any way.


import os
from promptnumber1 import prompt_one
from promptnumber2 import prompt_two
from promptnumber4 import prompt_four
from promptnumber5 import analyze
from gameHandler import game_counter, del_format
from password import run_password
from tqdm import tqdm
import time

# hard coded first console ever
wii_info = {"Wii #1": "LU75112317",
            }

time.sleep(3.5)
print("\n\n")
for i in tqdm(range(1000)):
    time.sleep(0.000099)
print("\n\n")
time.sleep(1)

os.system("cls")

WIILOGO = '''
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣶⣿⣿⣶⡄⠀⠀⠀⠀⠀⠀⣠⣶⣿⣷⣦⡀
⢹⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣶⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⠇⠀⠀⢰⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿
⠈⣿⣿⣿⣿⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡿⠀⠀⠀⠘⢿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠸⣿⣿⣿⣿⣿⡿
⠀⢹⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⠇⠀⠀⠀⠀⠈⠛⠛⠛⠛⠁⠀⠀⠀⠀⠀⠀⠈⠛⠛⠛⠋⠀
⠀⠀⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠸⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⠙⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⠃⠀⠀⠀⠀⠀⣤⣤⣤⣤⣤⣤⠀⠀⠀⠀⠀⠀⣤⣤⣤⣤⣤⡄
⠀⠀⠀⢿⣿⣿⣿⣿⣧⠀⠀⠀⠀⢸⣿⣿⣿⣿⡏⠀⢻⣿⣿⣿⣿⡄⠀⠀⠀⠀⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠸⣿⣿⣿⣿⣿⡄⠀⠀⠀⣿⣿⣿⣿⣿⠁⠀⠘⣿⣿⣿⣿⣧⠀⠀⠀⢸⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⢻⣿⣿⣿⣿⣇⠀⠀⢸⣿⣿⣿⣿⡇⠀⠀⠀⢹⣿⣿⣿⣿⡀⠀⠀⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⡀⠀⣿⣿⣿⣿⣿⠀⠀⠀⠀⠈⣿⣿⣿⣿⣇⠀⢸⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⢻⣿⣿⣿⣿⣇⢸⣿⣿⣿⣿⠇⠀⠀⠀⠀⠀⢹⣿⣿⣿⣿⡀⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣾⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⣿⣿⠿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⣿⣿⡿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡇
'''
print(WIILOGO)

time.sleep(1.55)

os.system("cls")


def run_whole_program_wii():
    run_program = False
    while not run_program:

        print(WIILOGO)

        filler = "*"
        option_0 = "•Add Info"
        option_1 = "•Search Info"
        option_2 = "•EXIT"
        option_3 = "•Delete Info"
        option_4 = "•Cost vs. Profit Calculator"
        option_5 = "•Count Games in a File"
        option_6 = "•Remove Format from Count-File"

        print("\n")
        print(f"{filler:*^61}")
        print(f"\n\tWhat would you like to do?")
        print(f"\n\t{option_0:_<35}[1]")
        print(f"\t{option_1:_<35}[2]")
        print(f"\t{option_2:_<35}[3]")
        print(f"\t{option_3:_<35}[4]")
        print(f"\t{option_4:_<35}[5]")
        print(f"\t{option_5:_<35}[6]")
        print(f"\t{option_6:_<35}[7]")

        prompt_1 = input("\n\t\t_-+=**=+-_ : ").strip()

        os.system("cls")

        if prompt_1 == str(1):
            prompt_one()

        elif prompt_1 == str(2):
            prompt_two()

        elif prompt_1 == str(3):
            runrun = input("\nAre you sure you want to EXIT?"
                           "\n(*Yes // Y // 3*)"
                           "\n(*No // N // Enter*)"
                           "\n\t----- : ").strip().lower()

            if runrun == "yes" or runrun == "y" or runrun == "3":
                run_program = True
                print("\n\t Your logbook is done running.")
                os.system("cls")
                break
            elif runrun == "no" or runrun == "n" or runrun == "":
                continue

        elif prompt_1 == str(4):
            prompt_four()

        elif prompt_1 == str(5):
            analyze()

        elif prompt_1 == str(6):
            game_counter()

        elif prompt_1 == str(7):
            del_format()

        elif prompt_1 >= str(8):
            print(f"\n\n\n\n\n"
                  f"**************************************"
                  f"\n\n{prompt_1} is not a valid option -"
                  f"\n\nThe only acceptable answers are:"
                  f"\n\n[1], [2], [3], [4], [5], [6], or [7]."
                  f"\n\nPlease try again."
                  f"\n\n"
                  f"**************************************"
                  f"\n\n\n\n\n")
            continue


if __name__ == "__main__":
    run_password()
    run_whole_program_wii()
