import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


def ensure_file():
    """Creates expenses.csv with headers if it does not exist."""
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def save_expense(row):
    """Appends a single validated expense row to the CSV file."""
    ensure_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


def load_expenses():
    """Loads all expenses from the CSV file."""
    ensure_file()
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add_expense():
    """Prompts user for expense details, validates them, and saves to CSV."""
    print("\n--- Add New Expense ---")
    while True:
        date_str = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD format (e.g., 2026-11-15).")

    print(f"Suggested categories: {', '.join(CATEGORIES)}")
    category = input("Enter category: ").strip().capitalize()
    if not category:
        category = "General"

    description = input("Enter description: ").strip()
    if not description:
        description = "No description"

    while True:
        amount_str = input("Enter amount: ").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                print("Amount must be greater than 0. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid amount! Please enter a valid number.")

    row = {
        "date": date_str,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }
    save_expense(row)
    print("Expense saved successfully!")


def print_table(rows):
    """Displays expense rows in a clean table format."""
    if not rows:
        print("\nNo expenses found.")
        return

    print(f"\n{'DATE':<12} {'CATEGORY':<12} {'DESCRIPTION':<25} {'AMOUNT':>10}")
    print("-" * 62)
    for r in rows:
        print(f"{r['date']:<12} {r['category']:<12} {r['description']:<25} {float(r['amount']):>10.2f}")


def view_all():
    """Displays all recorded expenses."""
    print("\n--- All Expenses ---")
    rows = load_expenses()
    print_table(rows)


def filter_expenses():
    """Filters expenses by category or by month (YYYY-MM)."""
    rows = load_expenses()
    if not rows:
        print("\nNo expenses available to filter.")
        return

    print("\n--- Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Month (YYYY-MM)")
    sub = input("Choose filter option (1-2): ").strip()

    if sub == "1":
        cat = input("Enter category name: ").strip().lower()
        filtered = [r for r in rows if r["category"].lower() == cat]
        print_table(filtered)
    elif sub == "2":
        month = input("Enter month (YYYY-MM, e.g., 2026-10): ").strip()
        filtered = [r for r in rows if r["date"].startswith(month)]
        print_table(filtered)
    else:
        print("Invalid filter choice.")


def show_summary():
    """Displays category totals, grand total, and the single biggest expense."""
    rows = load_expenses()
    if not rows:
        print("\nNo expenses available for summary.")
        return

    totals = defaultdict(float)
    grand_total = 0.0
    biggest_row = None

    for r in rows:
        amt = float(r["amount"])
        totals[r["category"]] += amt
        grand_total += amt
        if biggest_row is None or amt > float(biggest_row["amount"]):
            biggest_row = r

    print("\n--- Category Summary ---")
    print(f"{'CATEGORY':<15} {'TOTAL':>10}")
    print("-" * 26)
    for cat, total in totals.items():
        print(f"{cat:<15} {total:>10.2f}")

    print("-" * 26)
    print(f"{'GRAND TOTAL':<15} {grand_total:>10.2f}")
    print(f"\nBiggest Single Expense: {biggest_row['description']} ({biggest_row['category']}) - {float(biggest_row['amount']):.2f} on {biggest_row['date']}")


def main():
    ensure_file()
    while True:
        print("\n======================================")
        print("  PROJECT 03: EXPENSE TRACKER MENU")
        print("======================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()