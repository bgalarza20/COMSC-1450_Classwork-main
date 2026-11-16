name = input("What is your name:")
item = input("Enter the number of items: ")
usd = input("Enter the price per item in USD:")
subtotal = int(item) * float(usd)
print("Total in USD: ", subtotal)
eur = subtotal * 0.92
print("Total in EUR: ", eur)
print("SYSTEM COMPLETE")