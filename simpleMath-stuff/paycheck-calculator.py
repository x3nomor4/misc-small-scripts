# estimated paycheck calculator, accounting for pre-approved partial withdrawal
# and an estimated tax percentage to be subtracted from the total.

TAX = 0.1099  # percentage in decimal format

print("---This program only runs once---\n\n")

PAY = input("Your hourly pay ($xx.xx): $")

total_hours = input("Total Hours: ")

net_pay = float(PAY) * float(total_hours)

real_pay = net_pay - (net_pay * TAX)

print(f"\nYour current total Net: ${round(real_pay, 2)}")

pd_loan = input("\nAmount taken from paycheck (not including fees): $")

pd_loan = float(pd_loan) + 3.00

new_amt = real_pay - float(pd_loan)

print(f"\nIncoming paycheck amount: ${round(new_amt, 2)}")
