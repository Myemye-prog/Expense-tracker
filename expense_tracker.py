import json
import csv
from datetime import datetime
from collections import Counter
from pathlib import Path

DATE_FORMAT = "%d-%m-%Y"
DATA_FILE = Path("expense.json")

class ExpenseTracker:
    def __init__(self):
        self.expense = []
        self.load()

    def load(self):
        if not DATA_FILE.exists():
            print("📂 No expense.json found. Starting fresh.")
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                print("❌ Invalid data format. Starting fresh.")
                return

            self.expense = []
            for item in data:
                self.expense.append({
                    "amount": float(item.get("amount", 0)),
                    "category": str(item.get("category", "Unknown")).strip().title(),
                    "description": str(item.get("description", "")).strip(),
                    "date": datetime.strptime(item.get("date", ""), DATE_FORMAT)
                })
            print(f"✅ Loaded {len(self.expense)} expenses.")
        except Exception as e:
            print(f"❌ Could not load data: {e}")
            self.expense = []

    def save(self):
        try:
            serializable = []
            for item in self.expense:
                serializable.append({
                    "amount": item["amount"],
                    "category": item["category"],
                    "description": item["description"],
                    "date": item["date"].strftime(DATE_FORMAT)
                })
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(serializable, f, indent=4)
            print("💾 Data saved successfully.")
        except Exception as e:
            print(f"❌ Could not save: {e}")

    def _get_expense_number(self, item):
        return self.expense.index(item) + 1

    # ====================== ADD ======================
    def add_expense(self):
        try:
            amount = float(input("💰 Enter amount: "))
            if amount <= 0:
                print("❌ Amount must be greater than 0.")
                return

            category = input("📁 Category: ").strip().title()
            if not category:
                print("❌ Category cannot be empty.")
                return

            description = input("📝 Description: ").strip()
            if not description:
                print("❌ Description cannot be empty.")
                return

            date_str = input("📅 Date (DD-MM-YYYY): ").strip()
            if not date_str or not self._is_valid_date(date_str):
                print("❌ Invalid date. Use DD-MM-YYYY.")
                return

            self.expense.append({
                "amount": amount,
                "category": category,
                "description": description,
                "date": datetime.strptime(date_str, DATE_FORMAT)
            })
            print("✅ Expense added successfully!")
        except ValueError:
            print("❌ Please enter a valid number.")

    def _is_valid_date(self, date_str):
        try:
            datetime.strptime(date_str, DATE_FORMAT)
            return True
        except ValueError:
            return False

    # ====================== VIEW ======================
    def view_expenses(self, sort_by_date: bool = True):
        if not self.expense:
            print("📭 No expenses found.")
            return

        if sort_by_date:
            sorted_exp = sorted(self.expense, key=lambda x: x["date"], reverse=True)
        else:
            sorted_exp = self.expense

        print("\n" + "="*50)
        print("           ALL EXPENSES (newest first)")
        print("="*50)
        for item in sorted_exp:
            self._print_expense(item)
        print()

    def _print_expense(self, item):
        print(f"  #{self._get_expense_number(item)}")
        print(f"  Amount     : ₹{item['amount']:,.2f}")
        print(f"  Category   : {item['category']}")
        print(f"  Description: {item['description']}")
        print(f"  Date       : {item['date'].strftime(DATE_FORMAT)}")
        print("-"*40)

    # ====================== DELETE ======================
    def delete_expense(self):
        if not self.expense:
            print("📭 No expenses.")
            return
        try:
            num = int(input("Enter expense number to delete: "))
            if num < 1 or num > len(self.expense):
                print("❌ Invalid number.")
                return

            item = self.expense[num - 1]
            print("\nExpense to delete:")
            self._print_expense(item)

            if input("Confirm delete? (y/n): ").strip().lower() == "y":
                self.expense.pop(num - 1)
                print("✅ Deleted successfully.")
            else:
                print("❌ Cancelled.")
        except ValueError:
            print("❌ Please enter a valid number.")

    # ====================== EDIT ======================
    def edit_expense(self):
        if not self.expense:
            print("📭 No expenses.")
            return

        try:
            num = int(input("\nEnter expense number to edit: "))
            if num < 1 or num > len(self.expense):
                print("❌ Invalid number.")
                return

            item = self.expense[num - 1]
            print("\nCurrent:")
            self._print_expense(item)

            # Amount
            new_amt = input("New amount (blank = keep): ").strip()
            if new_amt:
                item["amount"] = float(new_amt)

            # Category
            new_cat = input("New category (blank = keep): ").strip().title()
            if new_cat:
                item["category"] = new_cat

            # Description
            new_desc = input("New description (blank = keep): ").strip()
            if new_desc:
                item["description"] = new_desc

            # Date
            new_date = input("New date (DD-MM-YYYY) [blank = keep]: ").strip()
            if new_date and self._is_valid_date(new_date):
                item["date"] = datetime.strptime(new_date, DATE_FORMAT)
            elif new_date:
                print("❌ Invalid date.")

            print("✅ Expense updated!")
        except ValueError:
            print("❌ Invalid input.")

    # ====================== SEARCH ======================
    def search_expenses(self):
        if not self.expense:
            print("📭 No expenses.")
            return

        print("\n" + "="*40)
        print("          SEARCH EXPENSES")
        print("="*40)
        print("1. By Category")
        print("2. By Description/Keyword")
        print("3. By Exact Date")
        print("4. By Date Range")
        print("5. Show All (Newest First)")
        print("6. Back")

        choice = input("\nChoose (1-6): ").strip()

        if choice == "1":
            cat = input("Category: ").strip().lower()
            results = [i for i in self.expense if i["category"].lower() == cat]
        elif choice == "2":
            kw = input("Keyword: ").strip().lower()
            results = [i for i in self.expense if kw in i["description"].lower()]
        elif choice == "3":
            d = input("Date (YYYY-MM-DD): ").strip()
            try:
                date = datetime.strptime(d, "%Y-%m-%d")
                results = [i for i in self.expense if i["date"].strftime("%Y-%m-%d") == d]
            except ValueError:
                results = []
                print("❌ Invalid date format.")
        elif choice == "4":
            try:
                start = datetime.strptime(input("Start date (YYYY-MM-DD): "), "%Y-%m-%d")
                end = datetime.strptime(input("End date (YYYY-MM-DD): "), "%Y-%m-%d")
                results = [i for i in self.expense if start <= i["date"] <= end]
            except ValueError:
                results = []
                print("❌ Invalid date.")
        elif choice == "5":
            self.view_expenses(sort_by_date=True)
            return
        else:
            return

        if not results:
            print(f"❌ No expenses found for your search.")
        else:
            print(f"\n✅ Found {len(results)} expense(s). Showing newest first:")
            for i in sorted(results, key=lambda x: x["date"], reverse=True):
                self._print_expense(i)

    # ====================== DASHBOARD ======================
    def summary_dashboard(self):
        if not self.expense:
            print("📭 No expenses yet!")
            return

        total = sum(e["amount"] for e in self.expense)
        avg = total / len(self.expense)

        highest = max(self.expense, key=lambda x: x["amount"])
        lowest = min(self.expense, key=lambda x: x["amount"])

        cat_counts = Counter(e["category"] for e in self.expense)
        most_common = cat_counts.most_common(1)

        print("\n" + "="*50)
        print("          EXPENSE SUMMARY DASHBOARD")
        print("="*50)
        print(f"📊 Total expenses    : {len(self.expense)}")
        print(f"💰 Total spending    : ₹{total:,.2f}")
        print(f"📈 Average per expense : ₹{avg:,.2f}")
        print(f"🏆 Highest expense   : ₹{highest['amount']:,.2f} ({highest['category']})")
        print(f"📉 Lowest expense    : ₹{lowest['amount']:,.2f} ({lowest['category']})")
        print(f"🔥 Most common cat   : {most_common[0][0]} ({most_common[0][1]} times)")
        print("="*50)

    # ====================== MAIN MENU ======================
    def run(self):
        while True:
            print("\n" + "="*50)
            print("            EXPENSE TRACKER")
            print("="*50)
            print("1. Add Expense")
            print("2. View Expenses")
            print("3. Delete Expense")
            print("4. Edit Expense")
            print("5. Search Expenses")
            print("6. Summary Dashboard")
            print("7. Export to CSV")
            print("8. Save")
            print("9. Exit")
            print("="*50)

            choice = input("Enter choice (1-9): ").strip()

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.delete_expense()
            elif choice == "4":
                self.edit_expense()
            elif choice == "5":
                self.search_expenses()
            elif choice == "6":
                self.summary_dashboard()
            elif choice == "7":
                self.export_to_csv()
            elif choice == "8":
                self.save()
            elif choice == "9":
                self.save()
                print("👋 Thanks for using the Expense Tracker!")
                break
            else:
                print("❌ Invalid choice.")

    def export_to_csv(self):
        if not self.expense:
            print("📭 No expenses to export.")
            return
        name = input("Filename (default: expenses.csv): ").strip() or "expenses.csv"
        try:
            with open(name, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["amount", "category", "description", "date"])
                writer.writeheader()
                for item in self.expense:
                    writer.writerow({
                        "amount": item["amount"],
                        "category": item["category"],
                        "description": item["description"],
                        "date": item["date"].strftime(DATE_FORMAT)
                    })
            print(f"✅ Exported {len(self.expense)} expenses to {name}")
        except Exception as e:
            print(f"❌ Export failed: {e}")


# ====================== RUN ======================
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.run()
