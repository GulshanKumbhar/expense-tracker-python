expenses = []

while True:
    try:
        print()
        print("========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expense")
        print("4. Delete Expense by Name")
        print("5. View Highest Expense")
        print("6. Exit")
        print("-------------------------------------")

        user_choice = int(input("Enter your choice: "))

        if user_choice == 1:
            category = input("Enter Expense Category (Food/Travel/Shopping/Education): ")
            name = input("Enter Expense Name: ")
            amount = float(input("Enter Expense Amount: ₹"))

            expense = {
                "Expense_category": category,
                "Expense_name": name,
                "Expense_amount": amount
            }

            expenses.append(expense)
            print("✅ Expense added successfully!")

        elif user_choice == 2:

            if len(expenses) == 0:
                print("No expense records found.")

            else:
                print("\n========== All Expenses ==========")

                for expense in expenses:
                    print("-------------------------------------")
                    print(f"Category : {expense['Expense_category']}")
                    print(f"Name     : {expense['Expense_name']}")
                    print(f"Amount   : ₹{expense['Expense_amount']}")

        elif user_choice == 3:

            if len(expenses) == 0:
                print("No expense records found.")

            else:
                total = 0

                for expense in expenses:
                    total += expense["Expense_amount"]

                print(f"Total Expense: ₹{total}")

        elif user_choice == 4:

            if len(expenses) == 0:
                print("No expense records found.")

            else:
                remove_expense = input("Enter Expense Name to Delete: ")

                found = False

                for expense in expenses:
                    if expense["Expense_name"].lower() == remove_expense.lower():
                        expenses.remove(expense)
                        found = True
                        print("Expense deleted successfully!")
                        break

                if found == False:
                    print("Expense not found.")

        elif user_choice == 5:

            if len(expenses) == 0:
                print("No expense records found.")

            else:
                highest = expenses[0]

                for expense in expenses:
                    if expense["Expense_amount"] > highest["Expense_amount"]:
                        highest = expense

                print("\n========== Highest Expense ==========")
                print(f"Category : {highest['Expense_category']}")
                print(f"Name     : {highest['Expense_name']}")
                print(f"Amount   : ₹{highest['Expense_amount']}")

        elif user_choice == 6:
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 to 6.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")