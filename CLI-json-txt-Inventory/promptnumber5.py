# CALCULATING PROFIT BASED ON USER-INPUT ONLY

def analyze():
    calculating = True
    while calculating:
        initial_cost = input("\n\nHow much is the total initial cost?"
                             "\n(Including all additional software,hardware, etc.)"
                             "\n\n\t--Enter-- : ")

        selling_cost = input("\n\nHow much is the unit being sold for? : ")

        profit = float(selling_cost) - float(initial_cost)
        if profit >= 0.01:
            print(f"\nYou made profit.")
        elif profit <= 0:
            print(f"\nYou suffered a loss.")
        print(f"Your return : ${round(profit, 4)}")

        go_again = input("\n\nWould you like to run the calculator again?"
                         "\n(Press any key  *or*  No // N) : ").strip().lower()

        if go_again == "no" or go_again == "n":
            print("\nDone.")
            break

