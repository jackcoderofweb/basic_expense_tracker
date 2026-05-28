expenses = []
budget = 0


def show_menu():
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Show Total")
    print("5. Set Budget")
    print("6. Check Budget Status")
    print("7. Exit")
    print("===========================")


def add_expense():
    name = input("Enter expense name: ").strip()
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
        expenses.append({"name": name, "amount": amount})
        print("Expense added successfully!")
    except ValueError:
        print("Error: Please enter a valid number for amount.")


def set_budget():
    global budget
    try:
        budget = float(input("Enter your budget: Rs. "))
        if budget <= 0:
            print("Budget must be greater than 0!")
            budget = 0
            return
        print("Budget set successfully!")
    except ValueError:
        print("Error: Please enter a valid number.")


def delete_expense():
    view_expenses()
    if len(expenses) == 0:
        return
    try:
        index = int(input("Enter expense number to delete: ")) - 1
        if index >= 0 and index < len(expenses):
            removed = expenses.pop(index)
            print(f"Deleted: {removed['name']}")
        else:
            print("Invalid number.")
    except ValueError:
        print("Error: Please enter a valid number.")


def show_total():
    total = 0
    for i in range(len(expenses)):
        total = total + expenses[i]["amount"]
    print(f"Total Expenses: Rs. {total}")


def set_budget():
    global budget
    budget = float(input("Enter your budget: Rs. "))
    print("Budget set successfully!")


def check_budget():
    global budget
    if budget == 0:
        print("Please set a budget first.")
        return
    total = 0
    for i in range(len(expenses)):
        total = total + expenses[i]["amount"]
    remaining = budget - total
    print(f"Budget:     Rs. {budget}")
    print(f"Spent:      Rs. {total}")
    if remaining >= 0:
        print(f"Remaining:  Rs. {remaining}")
    else:
        print(f"Over Budget by: Rs. {abs(remaining)}")


while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        show_total()
    elif choice == "5":
        set_budget()
    elif choice == "6":
        check_budget()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")