import json
import os

FILE ="expenses.json"

def load():
    if not os.path.exists(FILE):
        return[]
    with open(FILE, "r") as f:
        return json.load(f)
def save(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add(description,amount,category):
    expenses = load()
    expenses.append({
        "description": description,
        "amount": float(amount),
        "category": category
    })
    save(expenses)
    print(f"Added: {description} - ${amount}")

def list_expenses():
    expenses = load()
    if not expenses:
        print("No expense yet")
        return
    for expense in expenses:
        print(f"{expense['description']} - ${expense['amount']} ({expense['category']})")

def summary():
    expenses = load()
    if not expenses:
        print("No expenses yet")
        return
    totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category not in totals:
            totals[category] = 0
        totals[category] += amount
    print("\n--- Summary by category ---")
    for category, total in totals.items():
        print(f"{category}: ${round(total,2)}")

add("Coffee", 4.50, "food")
add("AWS bill", 12.00, "tech")
add("Notebook", 3.99, "supplies")
add("Lunch", 15.00, "food")
list_expenses()
summary()