import json
from pathlib import Path

FILE_NAME = Path(__file__).with_name("tasks.json")


# Load previously saved tasks
def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save tasks to JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task(tasks):
    name = input("Enter task name: ").strip()

    if not name:
        print("Task name cannot be empty.")
        return

    tasks.append({
        "name": name,
        "completed": False
    })

    save_tasks(tasks)
    print("Task added successfully!")


# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"

        print(f"{index}. {task['name']} [{status}]")


# Get a valid task index
def get_task_index(tasks):
    view_tasks(tasks)

    if not tasks:
        return None

    try:
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            return number - 1

    except ValueError:
        pass

    print("Invalid task number.")
    return None


# Mark a task as completed
def complete_task(tasks):
    index = get_task_index(tasks)

    if index is not None:
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print("Task marked as completed!")


# Delete a task
def delete_task(tasks):
    index = get_task_index(tasks)

    if index is not None:
        tasks.pop(index)
        save_tasks(tasks)
        print("Task deleted successfully!")


# Main application
def main():
    try:
        tasks = load_tasks()

    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to load tasks: {error}")
        return

    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1 to 5.")


if __name__ == "__main__":
    main()