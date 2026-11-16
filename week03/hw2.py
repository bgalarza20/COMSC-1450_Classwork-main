
gpa = float(input("Enter your GPA: "))
sat = int(input("Enter your SAT score: "))
if gpa < 0.0 or gpa > 4.0:
    print("Invalid GPA")
elif sat < 0:
    print("Invalid SAT score")
elif gpa < 2.5:
    print("Rejected")
elif (gpa >= 3.0 and sat >= 1100) or (gpa >= 3.5 and sat >= 1000):
    print("Accepted")
else:
    print("Rejected")



weight = float(input("Enter weight: "))
if weight <= 2:
    print("Premium member: FREE SHIPPING")
if  weight > 2  and weight <= 5:
        print("Premium member: FREE SHIPPING")
elif weight > 5  and weight <= 10:
        print("$15 shipping")
elif weight > 10:
        print("$25 shipping")
elif weight < 0:
        print("Invalid weight")


order = float(input("Enter the order amount: $"))
distance = float(input("Enter the delivery distance (km): "))

if order >= 50:
    fee = 0
elif order >= 30:
    fee = 3
else:
    fee = 5

if distance > 5:
    fee += 2

print("Delivery fee: $", fee)
