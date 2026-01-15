print("Welcome to the Rollercoaster!")
height = float(input("What is your height(in cm): \n"))

if height >= 120:
    print("Hurrey!! you can ride the roallercoaster")
    age = int(input("What is your age: \n"))
    bill = 0
    if age <= 12:
        print(" Child ticket is $5")
        bill = 5
    elif age <= 18:
        print("Youth ticket is $12")
        bill = 12
    else:
        print("Adult ticket is $15")
        bill = 15
    wants_photo = input("Would you like to click a picture? Type Y for yes or N for no: \n")
    if wants_photo == "Y": #we will add $3 to the final price
        bill += 3

    print(f"Your final bill is: {bill}")
else:
    print("Drink some Complan shortie!!")