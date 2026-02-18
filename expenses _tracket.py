expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/etc): ")
    note = input("Enter note: ")

    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    print("✅ Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nDate\t\tAmount\tCategory\tNote")
    print("-" * 50)
    for e in expenses:
        print(f"{e['date']}\t{e['amount']}\t{e['category']}\t{e['note']}")

def total_expense():
    total = sum(e["amount"] for e in expenses)
    print(f"\n💰 Total Expense: {total}")

def category_summary():
    summary = {}
    for e in expenses:
        summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]

    print("\nCategory-wise Expense:")
    for cat, amt in summary.items():
        print(f"{cat}: {amt}")

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Exiting... 👋")
        break
    else:
        print("❌ Invalid choice")
