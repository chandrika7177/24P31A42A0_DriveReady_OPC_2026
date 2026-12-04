"""Day 4: Task planning and next-task recommendation."""

tasks = []
PRIORITY_RANK = {"high": 0, "medium": 1, "low": 2}


def add_task(title: str, priority: str, deadline: str) -> str:
    title, priority, deadline = title.strip(), priority.strip().lower(), deadline.strip()
    if not title or not deadline:
        return "Task title and deadline cannot be empty."
    if priority not in PRIORITY_RANK:
        return "Priority must be high, medium, or low."
    tasks.append({"title": title, "priority": priority, "deadline": deadline})
    return "Task saved."


def sorted_tasks():
    return sorted(tasks, key=lambda item: (
        PRIORITY_RANK[item["priority"]], item["deadline"]
    ))


def next_task() -> str:
    ordered = sorted_tasks()
    if not ordered:
        return "No tasks available."
    task = ordered[0]
    return (f'Recommended next: {task["title"]} '
            f'(priority: {task["priority"]}, deadline: {task["deadline"]})')


def list_tasks() -> str:
    ordered = sorted_tasks()
    if not ordered:
        return "No tasks available."
    return "\n".join(
        f'{i}. {t["title"]} | {t["priority"]} | {t["deadline"]}'
        for i, t in enumerate(ordered, start=1)
    )


def main():
    print("SmartOPC Day 4 — Task Planning")
    while True:
        command = input("Command (add / next / list / exit): ").strip().lower()
        if command == "exit":
            break
        if command == "add":
            title = input("Task title: ")
            priority = input("Priority (high/medium/low): ")
            deadline = input("Deadline (YYYY-MM-DD): ")
            print(add_task(title, priority, deadline))
        elif command == "next":
            print(next_task())
        elif command == "list":
            print(list_tasks())
        else:
            print("Choose add, next, list, or exit.")
    print("Goodbye!")


if __name__ == "__main__":
    main()
