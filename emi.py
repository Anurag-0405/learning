# Ask for the loan details
loan = float(input("Loan amount: "))
rate = float(input("Annual interest rate (%): ")) / 12 / 100
months = int(input("Number of months: "))

# EMI formula (rate must be above 0)
emi = loan * rate * (1 + rate) ** months / ((1 + rate) ** months - 1)

print("Monthly EMI:", round(emi, 2))
print("Total interest:", round(emi * months - loan, 2))

balance = loan
for month in range(1, months + 1):
    interest = balance * rate          # interest on what you still owe
    repaid = emi - interest            # the rest reduces the loan
    balance = balance - repaid
    print(month, round(interest, 2), round(repaid, 2), round(abs(balance), 2))