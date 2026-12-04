"""Day 6: Integrated SmartOPC customer, task, and expense agent."""

customers = []
tasks = []
expenses = []
PRIORITY_RANK = {"high": 0, "medium": 1, "low": 2}


def handle(raw: str) -> str:
    parts = [part.strip() for part in raw.split("|")]
    action = parts[0].lower()

    if action == "customer" and len(parts) == 3:
        if not parts[1] or not parts[2]:
            return "Customer name and contact cannot be empty."
        customers.append({"name": parts[1], "contact": parts[2]})
        return "Customer saved."

    if action == "task" and len(parts) == 4:
        title, priority, deadline = parts[1], parts[2].lower(), parts[3]
        if not title or not deadline:
            return "Task title and deadline cannot be empty."
        if priority not in PRIORITY_RANK:
            return "Priority must be high, medium, or low."
        tasks.append({"title": title, "priority": priority, "deadline": deadline})
        return "Task saved."

    if action == "expense" and len(parts) == 3:
        try:
            amount = float(parts[1])
        except ValueError:
            return "Expense amount must be numeric."
        if amount <= 0:
            return "Expense amount must be greater than zero."
        if not parts[2]:
            return "Expense category cannot be empty."
        expenses.append({"amount": amount, "category": parts[2].title()})
        return "Expense saved."

    if action == "customers" and len(parts) == 1:
        if not customers:
            return "No customers saved."
        return "\n".join(f'{c["name"]} — {c["contact"]}' for c in customers)

    if action == "tasks" and len(parts) == 1:
        if not tasks:
            return "No tasks saved."
        ordered = sorted(tasks, key=lambda t: (PRIORITY_RANK[t["priority"]], t["deadline"]))
        return "\n".join(
            f'{t["title"]} | {t["priority"]} | {t["deadline"]}' for t in ordered
        )

    if action == "next" and len(parts) == 1:
        if not tasks:
            return "No tasks available."
        task = min(tasks, key=lambda t: (PRIORITY_RANK[t["priority"]], t["deadline"]))
        return f'Recommended next task: {task["title"]} ({task["priority"]}, {task["deadline"]})'

    if action == "report" and len(parts) == 1:
        total = sum(item["amount"] for item in expenses)
        return (f"Customers: {len(customers)}\n"
                f"Tasks: {len(tasks)}\n"
                f"Total expenses: ₹{total:.2f}")

    if action == "help":
        return ("Commands: customer|name|contact, task|title|priority|deadline, "
                "expense|amount|category, customers, tasks, next, report, help, exit")
    return "Invalid command or format. Type 'help' for commands."


def main():
    print("SmartOPC Day 6 — Integrated Business Assistant")
    print("Type 'help' to view commands; type 'exit' to quit.")
    while True:
        raw = input("> ").strip()
        if raw.lower() in {"exit", "quit"}:
            print("SmartOPC: Goodbye!")
            break
        print(handle(raw))


if __name__ == "__main__":
    main()
