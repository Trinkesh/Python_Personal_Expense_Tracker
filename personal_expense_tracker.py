"""
Personal Expense Tracker
========================
A command-line app to track daily expenses.
Topics used: dicts, lists, JSON, file I/O, functions, exception handling,
             comprehensions, sets, *args/**kwargs, OOP basics
"""

import json
import os
from datetime import datetime


# ─────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────

DATA_FILE = "expenses.json"   # All expenses are saved here between sessions

CATEGORIES = {
    "1": "Food",
    "2": "Transport",
    "3": "Shopping",
    "4": "Health",
    "5": "Entertainment",
    "6": "Bills",
    "7": "Other",
}


# ─────────────────────────────────────────────
# FILE I/O  —  load & save
# ─────────────────────────────────────────────

def load_expenses() -> list:
    """
    Load expenses from the JSON file.

    - If the file doesn't exist yet, return an empty list (first run).
    - Uses a `with` statement so the file is closed automatically.
    - json.load() parses the file into a Python list of dicts.
    """
    if not os.path.exists(DATA_FILE):
        return []                          # No file yet — fresh start

    with open(DATA_FILE, "r") as f:        # "r" = read mode
        return json.load(f)                # JSON list → Python list


def save_expenses(expenses: list) -> None:
    """
    Save the expenses list to the JSON file.

    - json.dump() converts the Python list to JSON and writes it.
    - indent=2 makes the file human-readable (pretty-printed).
    - `with` ensures the file is safely closed even if an error occurs.
    """
    with open(DATA_FILE, "w") as f:        # "w" = write mode (overwrites)
        json.dump(expenses, f, indent=2)


# ─────────────────────────────────────────────
# CORE FUNCTIONS
# ─────────────────────────────────────────────

def add_expense(expenses: list) -> None:
    """
    Prompt the user for expense details and add a new entry.

    Each expense is stored as a dict:
    {
        "date":     "2025-06-17",
        "amount":   250.0,
        "category": "Food",
        "note":     "Lunch at Amchi Mumbai"
    }
    """
    print("\n── Add Expense ──")

    # --- Amount ---
    # Loop until the user enters a valid number
    while True:
        try:
            amount = float(input("Amount (₹): "))
            if amount <= 0:
                print("  Amount must be greater than 0.")
                continue
            break
        except ValueError:
            # float() raises ValueError if the string isn't a number
            print("  Please enter a valid number.")

    # --- Category ---
    print("\nCategories:")
    for key, name in CATEGORIES.items():   # .items() gives (key, value) tuples
        print(f"  {key}. {name}")

    while True:
        choice = input("Choose category (1-7): ").strip()
        if choice in CATEGORIES:           # Check if key exists in the dict
            category = CATEGORIES[choice]
            break
        print("  Invalid choice. Enter a number from 1 to 7.")

    # --- Note ---
    note = input("Note (optional): ").strip()

    # --- Date ---
    # datetime.now() returns current date & time
    # .strftime() formats it as "YYYY-MM-DD"
    date = datetime.now().strftime("%Y-%m-%d")

    # Build the expense dict and append to the list
    expense = {
        "date":     date,
        "amount":   amount,
        "category": category,
        "note":     note,
    }
    expenses.append(expense)
    save_expenses(expenses)

    print(f"\n  ✓ Added ₹{amount:.2f} under {category} on {date}")


def view_all(expenses: list) -> None:
    """
    Print every expense in a formatted table.

    - Uses enumerate() to show a row number beside each entry.
    - f-strings with format specs (:<15) for neat column alignment.
    """
    print("\n── All Expenses ──")

    if not expenses:
        print("  No expenses recorded yet.")
        return

    # Table header
    print(f"\n  {'#':<4} {'Date':<12} {'Category':<14} {'Amount':>10}  Note")
    print("  " + "─" * 60)

    total = 0.0
    for i, exp in enumerate(expenses, start=1):   # enumerate starts index at 1
        print(
            f"  {i:<4} "
            f"{exp['date']:<12} "
            f"{exp['category']:<14} "
            f"₹{exp['amount']:>8.2f}  "   # .2f = 2 decimal places, right-aligned
            f"{exp['note']}"
        )
        total += exp["amount"]

    print("  " + "─" * 60)
    print(f"  {'TOTAL':<30} ₹{total:>8.2f}\n")


def view_by_category(expenses: list) -> None:
    """
    Group expenses by category and show subtotals.

    - Uses a dict comprehension to build category → [amounts] mapping.
    - Uses a set comprehension to find all unique categories present.
    """
    print("\n── Expenses by Category ──")

    if not expenses:
        print("  No expenses recorded yet.")
        return

    # Set comprehension — unique categories in current data
    categories_present = {exp["category"] for exp in expenses}

    # Dict comprehension — category → list of amounts
    grouped = {
        cat: [exp["amount"] for exp in expenses if exp["category"] == cat]
        for cat in categories_present
    }

    print(f"\n  {'Category':<16} {'Count':>6} {'Total':>12} {'Average':>12}")
    print("  " + "─" * 50)

    grand_total = 0.0
    for cat, amounts in sorted(grouped.items()):   # sorted() alphabetically
        total   = sum(amounts)
        average = total / len(amounts)
        grand_total += total
        print(f"  {cat:<16} {len(amounts):>6} ₹{total:>10.2f} ₹{average:>10.2f}")

    print("  " + "─" * 50)
    print(f"  {'GRAND TOTAL':<16} {len(expenses):>6} ₹{grand_total:>10.2f}\n")


def monthly_summary(expenses: list) -> None:
    """
    Show total spending grouped by month (YYYY-MM).

    - Slices the date string: "2025-06-17"[:7] → "2025-06"
    - Dict comprehension builds month → total mapping.
    """
    print("\n── Monthly Summary ──")

    if not expenses:
        print("  No expenses recorded yet.")
        return

    # Extract unique months using a set comprehension, then sort them
    months = sorted({exp["date"][:7] for exp in expenses})

    print(f"\n  {'Month':<12} {'Expenses':>10} {'Total':>12}")
    print("  " + "─" * 36)

    for month in months:
        # List comprehension: pick only expenses in this month
        month_exps = [exp for exp in expenses if exp["date"].startswith(month)]
        total = sum(exp["amount"] for exp in month_exps)
        print(f"  {month:<12} {len(month_exps):>10} ₹{total:>10.2f}")

    print()


def search_expenses(expenses: list) -> None:
    """
    Search expenses by keyword in the note field.

    - .lower() makes the search case-insensitive.
    - `in` operator checks if the keyword is a substring.
    """
    print("\n── Search Expenses ──")
    keyword = input("Enter keyword to search: ").strip().lower()

    # List comprehension with condition
    results = [
        exp for exp in expenses
        if keyword in exp["note"].lower()
    ]

    if not results:
        print(f"  No expenses found matching '{keyword}'.")
        return

    print(f"\n  Found {len(results)} result(s):\n")
    for exp in results:
        print(f"  {exp['date']}  {exp['category']:<14} ₹{exp['amount']:.2f}  {exp['note']}")
    print()


def delete_expense(expenses: list) -> None:
    """
    Delete an expense by its row number.

    - Shows the list first so the user can pick the right number.
    - list.pop(index) removes the item at that position.
    """
    view_all(expenses)

    if not expenses:
        return

    while True:
        try:
            choice = int(input("Enter row number to delete (0 to cancel): "))
            if choice == 0:
                return
            if 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)   # convert 1-based to 0-based
                save_expenses(expenses)
                print(f"\n  ✓ Deleted: ₹{removed['amount']:.2f} — {removed['category']} on {removed['date']}\n")
                return
            else:
                print(f"  Please enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("  Please enter a valid number.")


def quick_stats(expenses: list) -> None:
    """
    Show a quick dashboard: total, this month, biggest expense, top category.

    Demonstrates: max() with key=, generator expressions, dict.get().
    """
    print("\n── Quick Stats ──")

    if not expenses:
        print("  No expenses recorded yet.")
        return

    total = sum(exp["amount"] for exp in expenses)   # generator expression

    # This month's expenses
    this_month = datetime.now().strftime("%Y-%m")
    month_total = sum(
        exp["amount"] for exp in expenses
        if exp["date"].startswith(this_month)
    )

    # Biggest single expense — max() with a key function
    biggest = max(expenses, key=lambda exp: exp["amount"])

    # Top category by total spend
    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        # dict.get(key, default) returns 0 if key doesn't exist yet
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    top_cat = max(category_totals, key=category_totals.get)

    print(f"\n  Total all time    : ₹{total:,.2f}")
    print(f"  This month        : ₹{month_total:,.2f}")
    print(f"  Biggest expense   : ₹{biggest['amount']:.2f} ({biggest['category']}, {biggest['date']})")
    print(f"  Top category      : {top_cat} (₹{category_totals[top_cat]:,.2f})\n")


# ─────────────────────────────────────────────
# MAIN MENU
# ─────────────────────────────────────────────

def show_menu() -> None:
    """Print the main menu options."""
    print("\n╔══════════════════════════════╗")
    print("║   💰 Personal Expense Tracker ║")
    print("╠══════════════════════════════╣")
    print("║  1. Add expense              ║")
    print("║  2. View all expenses        ║")
    print("║  3. View by category         ║")
    print("║  4. Monthly summary          ║")
    print("║  5. Search by keyword        ║")
    print("║  6. Delete an expense        ║")
    print("║  7. Quick stats              ║")
    print("║  0. Exit                     ║")
    print("╚══════════════════════════════╝")


def main() -> None:
    """
    Entry point — runs the main loop.

    - Loads expenses once at start.
    - Keeps looping until the user enters 0.
    - Passes the same `expenses` list to every function so changes persist.
    """
    # Load existing data from file (or start with empty list)
    expenses = load_expenses()
    print(f"\n  Loaded {len(expenses)} expense(s) from {DATA_FILE}")

    # Menu dispatch — maps user input to a function
    # Each function receives `expenses` so it can read/modify it
    actions = {
        "1": add_expense,
        "2": view_all,
        "3": view_by_category,
        "4": monthly_summary,
        "5": search_expenses,
        "6": delete_expense,
        "7": quick_stats,
    }

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Your expenses are saved. 👋\n")
            break
        elif choice in actions:
            # Call the matching function, passing expenses list
            actions[choice](expenses)
        else:
            print("  Invalid choice. Please enter 0–7.")


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

# This block only runs when you execute the file directly:
#   python expense_tracker.py
# It does NOT run if this file is imported as a module.
if __name__ == "__main__":
    main()