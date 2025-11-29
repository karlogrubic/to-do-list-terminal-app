import json

FILE_NAME = "tasks.json"

try:
    with open(FILE_NAME, "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []

def add_task():
    title = input("Enter title for the task: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    description = input("Enter description (optional): ").strip()
    due_date = input("Enter due date (YYYY-MM-DD, optional): ").strip()
    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "status": "pending"
    })
    print(f"Task '{title}' added successfully.\n")

def view_tasks():
    if not tasks:
        print("No tasks found.\n")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task['title']} ({task['status']})")
        if task['description']:
            print(f"   Description: {task['description']}")
        if task['due_date']:
            print(f"   Due date: {task['due_date']}")
    print()

def update_task():
    if not tasks:
        print("No tasks to update.\n")
        return
    title = input("Enter the title of the task to update: ").strip().lower()
    for task in tasks:
        if task["title"].lower() == title:
            print("Press Enter to skip updating a field.")
            new_title = input(f"Title [{task['title']}]: ").strip()
            new_description = input(f"Description [{task['description']}]: ").strip()
            new_due_date = input(f"Due date [{task['due_date']}]: ").strip()
            new_status = input(f"Status [{task['status']}]: ").strip().lower()

            if new_title:
                task["title"] = new_title
            if new_description:
                task["description"] = new_description
            if new_due_date:
                task["due_date"] = new_due_date
            if new_status in ["pending", "completed"]:
                task["status"] = new_status

            print(f"Task '{task['title']}' updated successfully.\n")
            return
    print("Task not found.\n")

def delete_task():
    if not tasks:
        print("No tasks to delete.\n")
        return
    title = input("Enter the title of the task to delete: ").strip().lower()
    for task in tasks:
        if task["title"].lower() == title:
            tasks.remove(task)
            print(f"Task '{task['title']}' deleted successfully.\n")
            return
    print("Task not found.\n")

while True:
    action = input("""Choose a number:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
Anything else to Exit
> """).strip()

    if action == "1":
        add_task()
    elif action == "2":
        view_tasks()
    elif action == "3":
        update_task()
    elif action == "4":
        delete_task()
    else:
        break

with open(FILE_NAME, "w") as file:
    json.dump(tasks, file, indent = 4)