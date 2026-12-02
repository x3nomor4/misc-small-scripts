import json
import os


# ADDING NEW INFO


def prompt_one():
    active_run = True
    while active_run:
        print(f"\nThis is your current serial number log --\n")
        with open("C:\\Users\\tacti\\Desktop\\Py JSON Containers\\wii_SN.json", "r") as file:
            data = json.load(file)

        for k, v in data.items():
            print(f"{k} --> {v}")

        keep_going = input("\nWould you like to keep adding a Wii?"
                           "\n(Press any key  *or*  No // N : )").strip().lower()
        if keep_going == "no" or keep_going == "n":
            break

        add_1 = input(str("\nWhat number of Wii are you adding? : ")).strip().upper()

        serial_add = input(str("\nWhat is the serial number? : ")).strip().upper()

        print(f"\nWii #{add_1} was successfully added. If this is an error, edit your JSON file.")

        data.update({f'Wii #{add_1}': f'{serial_add}'})

        with open("C:\\Users\\tacti\\Desktop\\Py JSON Containers\\wii_SN.json", "w") as f:
            json.dump(data, f, indent=4)
        print(f"\nYour updated tracker is now --\n")
        for k, v in data.items():
            print(f"{k} --> {v}")

        re_run = input("Would you like to perform another action?"
                       "\n(Yes // Y  *or*  No // N : )").strip().lower()

        if re_run == "yes" or re_run == "y":
            break
        elif re_run == "no" or re_run == "n":
            active_run = False
