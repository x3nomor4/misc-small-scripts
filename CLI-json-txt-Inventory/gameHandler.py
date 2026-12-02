import os
import json
# GAME COUNTER AND OPTIONAL END FORMAT DELETER TO .TXT FILE
# File uses hard-coded paths to text and json files
# For Read-Only use please


def game_counter():
    handling = True
    while handling:

        direct = input("\n\nWhat is the name of the file you want counted?"
                       "\n(Include format (i.e. .txt, .csv, etc.))"
                       "\n*----vv----*----vv----*----vv----*----vv----*"
                       "\n(This File should be in AllGameInfo)"
                       "\n\n\tEnter --- ").strip()
        try:
            with open(f"C:\\Users\\tacti\\Desktop\\AllGameinfo\\{direct}", "r") as c:
                lines = len(c.readlines())
                print(f"\n\nNumber of games: {lines}")
        except Exception as q:
            print(f"\n\n{q}"
                  f"\n\n\t\t*&! ^^There was an error ^^ !&*")

        re_count = input("\n\nWould you like to re-count another file?"
                         "\n(Press any key  *or*  No // N : )").strip().lower()

        if re_count == "no" or re_count == "n":
            handling = False


def del_format():
    deleting = True
    while deleting:
        path_name = input("\nWhat is the path of the file you want formatted?"
                          "\n(Enter using double-backslash!)"
                          "\n\n\t--- : ").strip()

        save_path = input("\n\nWhere would you like to save the File?"
                          "\n(Enter using double-backslash!)"
                          "\n\n\t--- : ").strip()

        deletion = input("\n\nHow many characters do you want removed? : ")

        try:
            with open(f"{path_name}", "r") as infile:
                with open(f"{save_path}", "w") as outfile:
                    for line in infile:
                        outfile.write(line[:-int(deletion)])
                        outfile.write("\n")

        except Exception as e:
            print(f"\n\n\t\tOh No!\n\n{e}\n")

        delete_again = input("\n\nRe-format another File?"
                             "\n(Press any key  *or*  No // N) : ").strip().lower()

        if delete_again == "no" or delete_again == "n":
            deleting = False

