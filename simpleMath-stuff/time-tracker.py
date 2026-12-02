# A simple program to act as a stopwatch for a user. The time may then be leveraged against a custom percentage or hourly rate.
# For personal use.

import time
import datetime

capture = True
while capture:
    start_time = input("Do you wish to start?: ").strip().lower()
    if start_time == "yes" or start_time == "y":
        initial = time.time()

        print(f"{datetime.datetime.now()}  is your start time.")
        capture = False
    elif start_time != "yes" or start_time != "y":
        print(start_time)

end_capture = True
while end_capture:
    end_time = input("\nDo you wish to end your current work?: ")
    if end_time == "yes" or end_time == "y":
        post = time.time()

        print(f"{datetime.datetime.now()}  is your end time.")
        end_capture = False
    elif end_time != "yes" or end_time != "y":
        print(end_time)

done = post - initial
final = done / 60
final_hour = final / 60
print(f"\n{round(final, 3)} minutes have elapsed.")
print(f"It took you exactly {round(final_hour, 3)} hours to complete.\n\n")


