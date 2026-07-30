"""
CODSOFT Python Programming Internship
Task 1: To-Do List Application

Features:
- Add tasks
- View tasks
- Mark tasks as complete
- Delete tasks
- Saves tasks to a file (todo_data.txt) so they persist between runs
"""

import os

FILE_NAME = "todo_data.txt"


def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                status, text = line.split("|", 1)
                tasks.append({"text": text, "done": status == "1"})
    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        for t in tasks:
            status = "1" if t["done"] else "0"
            f.write(f"{status}|{t['text']}\n")


def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty!\n")
        return
    print("\n--- YOUR TO-DO LIST ---")
    for i, t in enumerate(tasks, start=1):
        mark = "✔" if t["done"] else " "
        print(f"{i}. [{mark}] {t['text']}")
    print()


def add_task(tasks):
    text = input("Enter the new task: ").strip()
    if text:
        tasks.append({"text": text, "done": False})
        save_tasks(tasks)
        print("Task added!\n")
    else:
        print("Task cannot be empty.\n")


def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark as complete: "))
        tasks[num - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as complete!\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks.pop(num - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['text']}\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def main():
    tasks = load_tasks()
    menu = """
========== TO-DO LIST ==========
1. View tasks
2. Add task
3. Mark task as complete
4. Delete task
5. Exit
=================================
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
