import json


# DELETE WHOLE K:V PAIR (ITEM & SN)

def prompt_four():
    delete_active = True
    while delete_active:
        with open("C:\\Users\\tacti\\Desktop\\Py JSON Containers\\wii_SN.json", "r") as r:
            del_data = json.load(r)

        ask_delete_question = input("\nEnter the Serial Number for the item you want completely deleted : ").upper()
        for k, v in del_data.items():
            if v == ask_delete_question:
                del del_data[k]
                print(f"{k} for SN:{v} was deleted.")
                break
        else:
            print("\n\nThat SN does not exist, please try again!")
        with open("C:\\Users\\tacti\\Desktop\\Py JSON Containers\\wii_SN.json", "w") as f:
            json.dump(del_data, f, indent=4)

        do_over = input("\n\n\tDelete another item?"
                        "\n(Press any key  *or*  No // N): ").strip().lower()
        if do_over == "no" or do_over == "n":
            break
