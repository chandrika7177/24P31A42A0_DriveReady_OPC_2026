"""Day 3: In-memory customer management for SmartOPC."""

customers = []


def add_customer(name: str, contact: str) -> str:
    name, contact = name.strip(), contact.strip()
    if not name or not contact:
        return "Name and contact cannot be empty."
    customers.append({"name": name, "contact": contact})
    return f"Customer '{name}' added."


def list_customers() -> str:
    if not customers:
        return "No customers yet."
    return "\n".join(
        f'{i}. {item["name"]} — {item["contact"]}'
        for i, item in enumerate(customers, start=1)
    )


def search_customer(query: str) -> str:
    query = query.strip().lower()
    if not query:
        return "Enter a name to search."
    matches = [c for c in customers if query in c["name"].lower()]
    if not matches:
        return "No matching customer found."
    return "\n".join(f'{c["name"]} — {c["contact"]}' for c in matches)


def handle(command: str) -> str:
    parts = command.strip().split("|")
    action = parts[0].lower().strip()

    if action == "add" and len(parts) == 3:
        return add_customer(parts[1], parts[2])
    if action == "list" and len(parts) == 1:
        return list_customers()
    if action == "search" and len(parts) == 2:
        return search_customer(parts[1])
    if action == "help":
        return "Commands: add|name|contact, list, search|name, help, exit"
    return "Invalid command. Type 'help' to see the correct format."


def main():
    print("SmartOPC Day 3 — Customer Management")
    print("Commands: add|name|contact, list, search|name, help, exit")
    while True:
        command = input("> ").strip()
        if command.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        print(handle(command))


if __name__ == "__main__":
    main()
