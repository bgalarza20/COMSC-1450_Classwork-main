def process_atm_transactions(balance):
    transactions = 0
    while True:
        amount= float(input("enter transaction amount (0 to exit): "))
        if amount == 0:
            break
        elif amount >0:
            balance += amount
            transactions +=1
        else:
            if balance >= abs(amount):
                balance+= amount
                transactions +=1
            else:
             print("insufficient funds")
    return balance, transactions
def main():
    balance= float(input("enter initial balance: "))
    final_balance, transaction_count = process_atm_transactions(balance)
    print("final balance:", final_balance)
    print("successful transactions:", transaction_count)

main()
