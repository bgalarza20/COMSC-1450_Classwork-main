'''
number = float(input("Enter a number: "))
positive = number > 0
negative = number < 0
print("The number is positive:", positive)
print("The number is negative:", negative)

even = number % 2 == 0
print("The number is even:", even)
odd = number % 2 != 0
print("The number is odd:", odd)


number = input("Enter your age: ")
adult = int(number) >= 20
teenager = int(number) >= 13 and int(number) < 19
print("Is an adult:", adult)
print("Is a teenager:", teenager)   



temperature = float(input("Enter the temperature: "))
if temperature > 80:
    print("Hot")
else:
    print("Not hot")



num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
if num1 > num2:
    print(num1 , "is the larger number")
elif num2 > num1:
    print(num2 , "is the larger number")


score = float(input("Enter your score: "))
if score <= 100:
    print("Valid score")
else:
    print("Invalid score")


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
if num1 == num2:
    print("The numbers are equal")
elif num1 > num2:
    print("different")
elif num1 < num2:
    print("different")


pin = input("Enter the correct pin: ")
if pin == '1234':
    print("ACCESS GRANTED ")
else:
    print("ACCESS DENIED ")
    


temperature = float(input("Enter the temperature: "))
if temperature > 100:
    print("Very Hot")
elif temperature >= 80:
    print("Hot")
elif temperature >= 60:
    print("Warm")
else:
    print("Cold")
    

marks = float(input("Enter students marks: "))
if marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >= 60:
    print("D")
else:
    print("F")


num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
num3 = input("Enter the third number: ")
if num1 > num2 and num1 > num3:
    print(num1 , "is the larger number")
elif num2 > num1 and num2 > num3:
    print(num2 , "is the larger number")
elif num3 > num1 and num3 > num2:
    print(num3 , "is the larger number")



age = int(input("Enter your age: "))
ticket_type = input("Enter your ticket type: ").strip().lower()
if age <= 13 and ticket_type == "child":
    print("Child ticket $5")
elif 14 <= age <= 17 and ticket_type == "teenager":
    print("Teenager ticket $8")
elif 18 <= age <= 64 and ticket_type == "adult":
    print("Adult ticket $12")
elif age >= 65 and ticket_type == "senior":
    print("Senior ticket $7")
'''


num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

if operator == "+":
    print("Answer:", num1 + num2)
elif operator == "-":
    print("Answer:", num1 - num2)
elif operator == "*":
    print("Answer:", num1 * num2)
elif operator == "/":
    print("Answer:", num1 / num2)
else:
    print("Invalid operator")


x= input("enter your name:")
print("Hello " , x)
