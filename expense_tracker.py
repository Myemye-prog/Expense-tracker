import json
from datetime import datetime
from collections import Counter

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

        date = input("Enter the expense date (DD-MM-YYYY): ").strip()

        if not date:
            print("Date can't be empty")
            return

        try:
            datetime.strptime(date, "%d-%m-%Y")
        except ValueError:
            print("Please enter a valid date in DD-MM-YYYY format")
            return

        print(f"Amount: {amount}")
        print(f"Category: {category}")
        print(f"Description: {description}")
        print(f"Date: {date}")

        new_expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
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
        print("Date:", i.get("date", "No date"))   # <-- safe version (no KeyError)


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
    print("Date:", highest.get("date", "No Date"))


def edit_expense():
    if not expense:
        print("No expenses found.")
        return

    try:
        edit_num = int(input("\nEnter the expense number you want to edit: "))

        if edit_num < 1 or edit_num > len(expense):
            print("Invalid expense number.")
            return

        # Show current details
        i = expense[edit_num - 1]

        print("\nCurrent details:")
        print(f"Amount: {i['amount']}")
        print(f"Category: {i['category']}")
        print(f"Description: {i['description']}")
        print(f"Date: {i.get('date', 'No date')}")

        # Edit amount
        new_amount = input("Enter new amount (leave blank to keep old): ").strip()
        if new_amount:
            try:
                new_amount = int(new_amount)

                if new_amount <= 0:
                    print("Amount must be greater than 0.")
                    return

                i["amount"] = new_amount

            except ValueError:
                print("Amount must be a number.")
                return

        # Edit category
        new_category = input("Enter new category (leave blank to keep old): ").strip()
        if new_category:
            i["category"] = new_category

        # Edit description
        new_description = input("Enter new description (leave blank to keep old): ").strip()
        if new_description:
            i["description"] = new_description

        # Edit date
        new_date = input("Enter new date (DD-MM-YYYY) [leave blank to keep old]: ").strip()
        if new_date:
            try:
                datetime.strptime(new_date, "%d-%m-%Y")
                i["date"] = new_date
            except ValueError:
                print("Invalid date format! Keeping old date.")

        print("\n✅ Expense updated successfully!")

    except ValueError:
        print("Please enter a valid number.")


def search_expenses():
    """Search and filter expenses"""
    if not expense:
        print("No expenses found.")
        return

    print("\n===== SEARCH EXPENSES =====\n")
    print("1. Search by Category")
    print("2. Search by Description")
    print("3. Search by Date (YYYY-MM-DD)")
    print("4. Search by Date Range (YYYY-MM-DD to YYYY-MM-DD)")
    print("5. Show All Expenses")
    print("6. Back to Main Menu")

    search_choice = input("\nEnter your choice: ").strip()

    if search_choice == "1":
        cat = input("Enter category to search: ").strip().lower()
        results = [i for i in expense if i["category"].lower() == cat]
        if not results:
            print(f'No expenses found in category "{cat}"')
        else:
            print(f"\nFound {len(results)} expense(s) in category '{cat}':")
            for i in results:
                print_expense(i)

    elif search_choice == "2":
        desc = input("Enter description/keyword to search: ").strip().lower()
        results = [i for i in expense if desc in i["description"].lower()]
        if not results:
            print(f'No expenses found matching "{desc}"')
        else:
            print(f"\nFound {len(results)} expense(s) containing '{desc}':")
            for i in results:
                print_expense(i)

    elif search_choice == "3":
        date_str = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            search_date = datetime.strptime(date_str, "%Y-%m-%d")
            results = [i for i in expense if i["date"] == date_str]
            if not results:
                print(f'No expenses on {date_str}')
            else:
                print(f"\nFound {len(results)} expense(s) on {date_str}:")
                for i in results:
                    print_expense(i)
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD")

    elif search_choice == "4":
        start_str = input("Enter start date (YYYY-MM-DD): ").strip()
        end_str = input("Enter end date (YYYY-MM-DD): ").strip()
        try:
            start = datetime.strptime(start_str, "%Y-%m-%d")
            end = datetime.strptime(end_str, "%Y-%m-%d")
            results = [
                i for i in expense
                if start <= datetime.strptime(i["date"], "%Y-%m-%d") <= end
            ]
            if not results:
                print(f'No expenses between {start_str} and {end_str}')
            else:
                print(f"\nFound {len(results)} expense(s) from {start_str} to {end_str}:")
                for i in results:
                    print_expense(i)
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD")

    elif search_choice == "5":
        print("\nAll Expenses:")
        for i in expense:
            print_expense(i)
    else:
        print("Invalid choice.")
        return


def summary_dashboard():
    """Show a nice summary of all expenses"""
    if not expense:
        print("No expenses found. Add some first!")
        return

    total = 0
    for i in expense:
        total += i["amount"]

    if total == 0:
        print("No spending yet.")
        return

    # Highest, Lowest, Average
    highest = max(expense, key=lambda x: x["amount"])
    lowest = min(expense, key=lambda x: x["amount"])
    average = total / len(expense)

    # Most common category
    cat_counts = Counter(i["category"] for i in expense)
    most_common = cat_counts.most_common(1)[0]

    print("\n" + "=" * 40)
    print("===== EXPENSE SUMMARY DASHBOARD =====")
    print("=" * 40)
    print(f"Total number of expenses: {len(expense)}")
    print(f"Total spending: ₹{total:,.2f}")
    print(f"Average spending per expense: ₹{average:,.2f}")
    print(f"Lowest expense: ₹{lowest['amount']} ({lowest['category']})")
    print(f"Highest expense: ₹{highest['amount']} ({highest['category']})")
    print(f"Most common category: {most_common[0]} ({most_common[1]} times)")
    print("=" * 40)


def print_expense(i):
    """Prints one expense nicely (used by search and view)"""
    print(f"  Expense No. {expense.index(i) + 1}")
    print(f"  Amount: {i['amount']}")
    print(f"  Category: {i['category']}")
    print(f"  Description: {i['description']}")
    print(f"  Date: {i.get('date', 'No date')}")
    print("-" * 40)


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delete")
    print("4. Total spend")
    print("5. Highest spend")
    print("6. Edit Expense")
    print("7. Search Expenses")
    print("8. Summary Dashboard")
    print("9. Load expenses")
    print("10. Save expenses")
    print("11. Exit")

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
        edit_expense()
    elif choice == "7":
        search_expenses()
    elif choice == "8":
        summary_dashboard()
    elif choice == "9":
        load_expenses()
    elif choice == "10":
        save_expenses()
    elif choice == "11":
        print("Thanks for using the Expense Tracker!")
        break
    else:
        print("Invalid choice")
