print("Welcome to tip calculator")
total_bill = float(input("How much do you pay the bill?\n"))
#total bill might be a floating number not a fixed number
tip = float(input("How much do you pay the tip?\n"))
people = float(input("How many people to split the bill?\n"))
net_total = total_bill + tip
per_person = net_total / people
print("Each person should pay:", per_person )
