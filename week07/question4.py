def calculate_payroll():
    total_payroll = 0

    while True: 
        wage = float(input("Enter wage (negative to stop): "))
        if wage < 0:
            break
        hours = float(input("Enter hours worked: "))
        if hours > 40:
            overtime_hours= hours- 40
            pay = (40 * wage) + (overtime_hours * wage * 1.5)
        else:
            pay = hours * wage
            total_payroll += pay

        if total_payroll > 5000:
            print("payroll exceeded the budget.")
        return total_payroll

def main():
    total = calculate_payroll()
    print(f"Total payroll: ${total}")

main()
    