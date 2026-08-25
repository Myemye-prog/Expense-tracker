import json

expense = []


# Load existing expenses manually
def load_expenses():
    global expense

    try:
        with open("expense.json", "r") as file:
            expense = json.load(file)

        print("Expenses loaded successfully.")

    except FileNotFoundError:
        print("expense.json file not found.")

    except json.JSONDecodeError:
        print("Invalid JSON file.")


# Save expenses manually
def save_expenses():
    try:
        with open("expense.json", "w") as file:
            json.dump(expense, file, indent=4)

        print("Expenses saved successfully.")

    except PermissionError:
        print("Error: Permission denied. Cannot write to the file.")

    except OSError as e:
        print(f"Error while saving expenses: {e}")

    except TypeError:
        print("Error: Expenses contain data that cannot be converted to JSON.")

    except Exception as e:
        print(f"Unexpected error: {e}")


def add_expense():
    print("Adding expense...")

    try:
        amount = int(input("Enter the expense amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        category = input("Enter the expense category: ").strip()
        if not category:
            print("Category can't be empty")
            return

        description = input("Enter the expense description: ").strip()
        if not description:
            print("Description can't be empty")
            return

        print(f"Amount: {amount}")
        print(f"Category: {category}")
        print(f"Description: {description}")

        new_expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        expense.append(new_expense)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter valid amount")


def view_expenses():
    if not expense:
        print("No expense found.")
        return

    for number, i in enumerate(expense, start=1):
        print("\nExpense No.", number)
        print("Amount:", i["amount"])
        print("Category:", i["category"])
        print("Description:", i["description"])


def delete_expense():
    if not expense:
        print("No expense found.")
        return

    try:
        dlt = int(input("Enter the expense number you want to delete: "))

        if dlt < 1 or dlt > len(expense):
            print("Invalid expense number.")
            return

        expense.pop(dlt - 1)

        print("Expense deleted successfully.")

    except ValueError:
        print("Please enter a valid expense number")


def total_spending():
    if not expense:
        print("No expense found.")
        return

    total = 0
    for i in expense:
        total += i["amount"]

    print("\n===== TOTAL SPENDING =====")
    print("Total number of expenses:", len(expense))
    print("Total spending:", total)


def highest_expense():
    if not expense:
        print("No expenses found.")
        return

    highest = expense[0]

    for i in expense:
        if i["amount"] > highest["amount"]:
            highest = i

    print("\n===== HIGHEST EXPENSE =====")
    print("Amount:", highest["amount"])
    print("Category:", highest["category"])
    print("Description:", highest["description"])


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delete")
    print("4. Total spend")
    print("5. Highest spend")
    print("6. Load expenses")
    print("7. Save expenses")
    print("8. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        delete_expense()

    elif choice == "4":
        total_spending()

    elif choice == "5":
        highest_expense()

    elif choice == "6":
        load_expenses()

    elif choice == "7":
        save_expenses()

    elif choice == "8":
        print("Thanks for using the Expense Tracker!")
        break

    else:
        print("Invalid choice")
