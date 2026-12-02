import json


# SEARCHING EXISTING INFO


def prompt_two():
    global v
    with open("C:\\Users\\tacti\\Desktop\\Py JSON Containers\\wii_SN.json", "r") as file:
        data = json.load(file)

    overall_question = input("\n\nWould you like to display the whole logbook?"
                             "\n(Press any key  *or*  Yes // Y) : ").strip().lower()

    if overall_question == "yes" or overall_question == "y":
        print("\n\n\t\t\t---------- LOG BOOK ----------")
        for k, v in data.items():
            print(f"\n\t\t\t{k} --> {v}")
            continue
        print("\n\n\t\t\t---------- END OF LOG BOOK ----------")

    question_for_search = input(str("\nWhat serial number would you like to look up? : ")).strip().upper()
    for k, v in data.items():
        if v == question_for_search:
            print(f"\n\t\t{k} exists!")
            break
    if v != question_for_search:
        print(f"\n\t\t{question_for_search} is not a valid serial number!"
              "\n\t\tPlease try again!")
