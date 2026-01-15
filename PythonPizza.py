print("Welcome to Python Pizza Delivery")
size = input("Do you want Small, Medium or Large?\n")

if size == "small":
    print("Small pizza= $15 \n")
    bill = 15
    extra_toppings = input("Do you want extra toppings? \n")
    if extra_toppings == "yes":
        bill += 2
        print(f"your total bill is: ${bill} ")
    extra_cheese = input("Do you want extra cheese? \n")
    if extra_cheese == "yes":
        bill += 2
        print(f"your final bill is: ${bill} ")


if size == "medium":
    print("Your bill is $20 \n")
    bill = 20
    extra_toppings = input("Do you want extra toppings? \n")
    if extra_toppings == "yes":
        bill +=3
        print(f"your total bill is: ${bill} ")
    extra_cheese = input("Do you want extra cheese? \n")
    if extra_cheese == "yes":
        bill += 3
        print(f"your final bill is: ${bill} ")

if size == "large":
    print("Your bill is $25 \n")
    bill = 25
    extra_toppings = input("Do you want extra toppings? \n")
    if extra_toppings == "yes":
        bill += 5
        print(f"your total bill is: ${bill} ")
        extra_cheese = input("Do you want extra cheese? \n")
    if extra_cheese == "yes":
        bill += 5
        print(f"your final bill is: ${bill} ")
