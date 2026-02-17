print("(---- Welcome to Expense Calculator ----)")


income = int(input("Enter your monthly income: "))
print("Your income is:", income)

while True:
    print("\nWhat would you like to do?")
    print("1. Enter your expenses")
    print("2. View savings")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "3":
        print("Program ended. Thank you!")
        break

    elif choice == "1":
        print("\nEnter your expenses:")

        food = int(input("Food: "))
        rent = int(input("Rent/Hostel: "))
        transport = int(input("Transport: "))
        shopping = int(input("Shopping: "))
        other = int(input("Other: "))

        total_expenses = food + rent + transport + shopping + other

        print("\nTotal expenses:", total_expenses)

        balance = income - total_expenses
        if balance > 0:
            print("You saved:", balance)
        elif balance == 0:
            print("No savings, you spent all your income.")
        else:
            print("Overspending! You spent more than income by:", abs(balance))

    elif choice == "2":
        print("To view savings, please enter expenses first (option 1).")

    else:
        print("Invalid choice, try again.")
