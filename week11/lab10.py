
#1
def safe_divide():
    while True:
        try:
            num_a = float(input("Enter numerator (A): "))
            num_b = float(input("Enter denominator (B): "))
            result = num_a / num_b
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed. Please enter a non-zero denominator.")
        else:
            print(f"Correct result: {result}")
            break

#2
cart = ["Laptop", "Headphones", "Backpack", "Water Bottle"]

try:
    user_input = input("Enter the index of the item you want to view: ")
    index = int(user_input)
    print(f"Item at index {index}: {cart[index]}")
except ValueError:
    print("Error: Please enter a whole number instead of text.")
except IndexError:
    print("Error: The index is out of the valid range for this cart.")
except Exception as e:
    print(f"An unexpected problem occurred: {e}")

#3

f = None
try:
    f = open("grades.txt", "r")
    total = 0
    count = 0
    for line in f:
        total += int(line.strip())
        count += 1
        
    if count > 0:
        average = total / count
        print(f"Average grade: {average}")
    else:
        print("The file is empty.")
        
except FileNotFoundError:
    print("Warning: The file 'grades.txt' could not be found.")
except ValueError:
    print("Warning: Data corruption detected. A line in the file could not be converted to an integer.")
finally:
    if f is not None:
        f.close()
    print("File cleanup routine complete.")

#4


account_balance = 500

try:
    withdrawal = int(input("Enter an integer withdrawal amount: "))
    
    if withdrawal <= 0:
        raise ValueError("Withdrawal must be greater than $0.")
    if withdrawal > account_balance:
        raise ValueError("Insufficient funds available.")
        
except ValueError as e:
    print(e)
else:
    account_balance -= withdrawal
    print(f"Transaction successful. New account balance: ${account_balance}")




