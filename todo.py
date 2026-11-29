import json
from pathlib import Path

DATA_FILE = Path("todo.json")


def load_tasks() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour To-Do List:")
    for idx, task in enumerate(tasks, start=1):
        status = "x" if task.get("done") else " "
        print(f"  {idx}. [{status}] {task['title']}")


def add_task(tasks: list[dict]) -> None:
    title = input("Enter task description: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: {title}")


def toggle_task(tasks: list[dict]) -> None:
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to toggle done/undone: "))
        if 1 <= num <= len(tasks):
            task = tasks[num - 1]
            task["done"] = not task["done"]
            save_tasks(tasks)
            state = "completed" if task["done"] else "marked pending"
            print(f"Task #{num} {state}.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks: list[dict]) -> None:
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main() -> None:
    tasks = load_tasks()
    while True:
        print("\n--- To-Do Menu ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Toggle task status")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "eshh":
            print("hogee somberiii")

        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1 through 5.")


if __name__ == "__main__":
    main() 

#just trying to do update it from local to github if you see this in github then i did it properly
#and also ignore above note it is of no use in code

Print("thanks for using")

#doing 4th edit


