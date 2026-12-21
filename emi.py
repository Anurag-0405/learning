# Ask for the loan details
loan = float(input("Loan amount: "))
rate = float(input("Annual interest rate (%): ")) / 12 / 100
months = int(input("Number of months: "))

# EMI formula (rate must be above 0)
emi = loan * rate * (1 + rate) ** months / ((1 + rate) ** months - 1)

print("Monthly EMI:", round(emi, 2))
print("Total interest:", round(emi * months - loan, 2))