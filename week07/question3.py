def calculate_ticket_sales():
    total_sales =0
    tickets_sold= 0
    while True:
        age = int(input("enter age (-1 to exit): "))
        if age == -1:
            break
        if age <5:
            price = 0.00
        elif age <= 12:
            price= 8.00
        elif age <=59:
            price = 12.00
        else:
            price = 9.00
       
        total_sales += price
        tickets_sold += 1
  
    if tickets_sold >= 10:
       total_sales *= 0.95

    return total_sales, tickets_sold

def main():
    final_sales, ticket_count = calculate_ticket_sales()

    print("Total tickets sold:", ticket_count)
    print("Final sales amount: $", round(final_sales, 2))

main()
