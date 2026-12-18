# Expense Tracker - Installment 6: Every Job a Function
# Author: Ronie C. Tong
# An Expense Tracker to know where your money goes.

def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the footer with the author's name."""
    print("-" * 40)
    print(f"Made by: {name} | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an expense amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Ask for one expense and append it to the expenses list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    subtotal = 0.0
    count = 0

    for expense in expenses:
        subtotal += expense["amount"]
        count += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t {count}")
    print(f"  Subtotal:\t ${subtotal}")
    print(f"  Tax ({tax_percent}%):\t ${tax}")
    print(f"  Grand total:\t ${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * .90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the whole expense tracker."""
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer("Ronie C. Tong")


main()