#Subscripting
print("Hello"[0]) #in python counting starts from 0

#String
print("123" + "345" )

#Integers = whole number
print(123 + 345) #This is used to add numbers
#if anything in "" it will print as it is

#Large Integers
#if the numbers are large we use commas
#but in python use underscore instead of comma

print(135_234 + 1123_234)

#Float = Floating point number
print(3.5432)

#Boolean
print(True)
print(False)

print(type("Hello"))
print(type("123"))
print(type(123))
print(type(1.432))
print(type(True))

#finding length
name = input("Enter your name: \n")
print("Number of letters in your name:", len(name))


weight = 85
height = 1.85
bmi = weight / (height ** 2)
if bmi < 18.5:
    print ("Normal weight")
elif bmi < 25:
    print("Your weight is normal")
else:
    print("Over weight")
print("Your BMI is:", round(bmi, 1))