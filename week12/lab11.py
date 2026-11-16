'''
#1
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_details(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: ${self.price:.2f}")

    def apply_discount(self, percentage):
        discount_amount = self.price * (percentage / 100)
        self.price -= discount_amount


book1 = Book("The Lorax", "Dr. Seuss", 15.99)
book2 = Book("Batman", "Frank Miller", 12.50)

book1.apply_discount(10)

print("Book 1 Details (After 10% Discount):")
book1.get_details()

print("\nBook 2 Details (Regular Price):")
book2.get_details()


#2

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        """Calculates and returns the area of the rectangle."""
        return self.length * self.width

    def perimeter(self):
        """Calculates and returns the perimeter of the rectangle."""
        return 2 * (self.length + self.width)

    def disply(self):
        """Returns the formatted string representation of the rectangle."""
        return f"Length: {self.length}, Width: {self.width}"


if __name__ == "__main__":
    my_rectangle = Rectangle(5, 10)

print(my_rectangle)          

print("Area:", my_rectangle.area())
print("Perimeter:", my_rectangle.perimeter())


#3

class Pet:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.hunger = 50

    def feed(self):
        self.hunger -= 15
        if self.hunger < 0:
            self.hunger = 0

    def get_status(self):
        print(f"{self.name} the {self.species} has a hunger level of {self.hunger}.")


max_pet = Pet("Max", "Dog")
tweety_pet = Pet("Tweety", "Bird")

max_pet.feed()
max_pet.feed()

max_pet.get_status()
tweety_pet.get_status()


#4

class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.odometer = 0

    def drive(self, miles):
        self.odometer += miles

    def get_status(self):
        return f"A {self.make} {self.model} with {self.odometer} miles."


my_car = Car("Toyota", "Corolla")
my_car.drive(150)
my_car.drive(85)
print(my_car.get_status())


#5
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, score):
        self.grades.append(score)

    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


bob = Student("Bob")
bob.add_grade(85)
bob.add_grade(92)
bob.add_grade(78)
print(bob.get_average())

#6
class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, item_name, price):
        self.items[item_name] = price

    def get_total(self):
        return sum(self.items.values())


cart = ShoppingCart()
cart.add_item("Milk", 3.50)
cart.add_item("Bread", 2.00)
cart.add_item("Eggs", 4.25)
print(cart.get_total())
'''

#7
class BankAccount:
    def __init__(self, account_holder):
        self.__account_holder = account_holder
        self.__balance = 0.0

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds!")


account = BankAccount("Alice")
account.deposit(100)
account.withdraw(150)
account.withdraw(40)
print(account.get_balance())

try:
    print(account.__balance)
except AttributeError:
    print("Cannot access private attribute __balance directly")

