"""Day 2: Basic rule-based SmartOPC business assistant."""

def respond(message: str) -> str:
    text = message.lower().strip()

    if not text:
        return "Please type a message. Enter 'help' to see what I can do."
    if any(word in text for word in ("hello", "hi", "hey")):
        return "Hello! I am SmartOPC, your business assistant."
    if "help" in text:
        return "Try asking about OPC, customers, tasks, or expenses."
    if "opc" in text or "business" in text:
        return ("An OPC (One Person Company) is a company that can be formed "
                "with one member. I can help organize basic business activities.")
    if "customer" in text:
        return "Customer management is available in the SmartOPC customer feature."
    if "task" in text:
        return "Task planning helps you record work, priority, and deadline."
    if "expense" in text:
        return "Expense tracking helps record spending and summarize totals."
    return "I am not sure yet. Type 'help' to see supported topics."


def main():
    print("SmartOPC Day 2 — Business Assistant")
    print("Type 'help' for topics or 'exit' to quit.")
    while True:
        message = input("You: ").strip()
        if message.lower() in {"exit", "quit"}:
            print("SmartOPC: Goodbye!")
            break
        print("SmartOPC:", respond(message))


if __name__ == "__main__":
    main()
