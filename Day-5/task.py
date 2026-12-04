"""Day 5: Expense recording and reporting."""

expenses = []


def add_expense(amount, category: str, note: str = "") -> str:
    try:
        value = float(amount)
    except (TypeError, ValueError):
        return "Please enter a valid numeric amount."
    if value <= 0:
        return "Amount must be greater than zero."
    category = category.strip().title()
    if not category:
        return "Category cannot be empty."
    expenses.append({"amount": value, "category": category, "note": note.strip()})
    return "Expense saved."


def report() -> str:
    if not expenses:
        return "No expenses recorded."
    total = sum(item["amount"] for item in expenses)
    by_category = {}
    for item in expenses:
        category = item["category"]
        by_category[category] = by_category.get(category, 0) + item["amount"]

    lines = [f"Total expenses: ₹{total:.2f}", "By category:"]
    lines.extend(f"- {name}: ₹{value:.2f}"
                 for name, value in sorted(by_category.items()))
    return "\n".join(lines)


def main():
    print("SmartOPC Day 5 — Expense Tracking")
    while True:
        command = input("Command (add / report / exit): ").strip().lower()
        if command == "exit":
            break
        if command == "add":
            amount = input("Amount (INR): ")
            category = input("Category: ")
            note = input("Note (optional): ")
            print(add_expense(amount, category, note))
        elif command == "report":
            print(report())
        else:
            print("Choose add, report, or exit.")
    print("Goodbye!")


if __name__ == "__main__":
    main()
