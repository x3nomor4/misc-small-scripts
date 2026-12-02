# this company was a monstrosity to work for, and has lots of time restrictions and rules about attendance
# some rules were quite unrealistic but they still had to be followed.
# this code outlines a watered-down calculation for "Reliability" at the company.

import datetime
import os
import time

activity = True
while activity:

    try:
        while True:
            # scheduled hours per week x weeks scheduled to work
            scheduled = input('Total Hours scheduled this month: ')
            if scheduled != '':
                if float(scheduled) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # paid time taken / approved time
            pto_1 = input('Vacation Time: ')
            if pto_1 != '':
                if float(pto_1) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # unpaid / approved time
            pto_2 = input('Wellness: ')
            if pto_2 != '':
                if float(pto_2) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # unpaid / approved time
            pto_3 = input('VTO: ')
            if pto_3 != '':
                if float(pto_3) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # unpaid / unapproved time
            unscheduled = input('Total Unscheduled Hours: ')
            if unscheduled != '':
                if float(unscheduled) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # time worked outside of scheduled time / no rate increase
            overtime = input('Overtime: ')
            if overtime != '':
                if float(overtime) >= 0.0:
                    break
        print('*' * 45)
        while True:
            # amount of worked / approved hours
            worked = input('Total Daily Hours Worked: ')
            if worked != '':
                if float(worked) >= 0.0:
                    break
        print("\n")

        # harboring false hope of anything complicated going on behind the scenes
        print('*' * 88)
        print('Calculating... ' * 6)
        time.sleep(2)
        print('\tCalculating... ' * 6)
        time.sleep(1)
        print('Calculating... ' * 6)
        time.sleep(2)
        print('\tCalculating... ' * 6)
        time.sleep(1)
        print('*' * 88)


        def do_rel_things():
            overtime_actual = float(overtime) / 2
            approved = float(pto_1) + float(pto_2) + float(pto_3)
            actual = float(scheduled) - float(approved) + float(overtime_actual)
            print(f"\n\t{actual} is your actual amount of scheduled hours.\n\n")
            return round(actual, 4)


        def work_things():
            work_actual = float(worked) - float(unscheduled)
            print(f"\t{work_actual} hours are what you actually worked.\n\n")
            return round(work_actual, 4)


        def endingSum():
            per1 = do_rel_things()
            per2 = work_things()
            percent = per1 / per2
            reliability = 100 / percent
            print(f"\tYour Reliability is at {reliability}%\n")
            return round(reliability, 4)


        Reliability = endingSum()

        if 0 <= Reliability <= 94.99999:
            print(' ' * 20)
            print('\tOvertime or Shift Slide needed.\n')
        elif 94.999 <= Reliability <= 98.999:
            print(' ' * 20)
            print("\tFantastic.\n")
        elif Reliability >= 99:
            print(' ' * 20)
            print('\tThat is probably impossible...\n')
        elif Reliability <= 0:
            print(' ' * 20)
            print("\tYou did not work at all this month...\n")
        else:
            print('\n')

        # storing the text data in a local file to reference at next execution
        container = f"\n{Reliability}% -- {datetime.datetime.now()}"
        storage = "C:\\Users\\tacti\\Desktop\\Py JSON Containers\\Reliability_Storage.txt"
        # the storage location needs to be changed to user's specific destination

        with open(storage, 'a') as file:
            file.write(str(container))

        with open(storage, 'r') as file:
            print(f"\n\t\tThe last Reliability you calculated was {file.readlines().pop(-2).strip()}"
                  f"\n\t\tMake sure everything looks correct.")

    except KeyboardInterrupt:
        print("\tYou have stopped the Calculator.\n")
    except ValueError:
        print("\tEnter Only Numbers Please.\n")
    except Exception as e:
        print(e)
        print("\tSomething went wrong : (\n")
    finally:
        print("-" * 56)
        repeat = input("Would you like to Calculate again? (yes or no): ").lower().strip()
        print("-" * 56)
        if repeat == 'no'.strip():
            activity = False
            print("\n\tThanks for using the Reliability Calculator!\n")
        elif repeat == 'noo'.strip():
            activity = False
            print("\n\tThanks for using the Reliability Calculator!\n")
        elif repeat == 'nope'.strip():
            activity = False
            print("\n\tThanks for using the Reliability Calculator!\n")
        elif repeat == 'maybe'.strip():
            print("\n\t\tYou should have picked no.")
            activity = False
            print("\n\tThanks for using the Reliability Calculator!\n")

    for i in range(4):
        for j in range(55):
            print("#!!", end="")
        print("\n")
###
