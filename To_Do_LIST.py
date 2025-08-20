# To-Do List Application (Console Version)

tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("✅ Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\n📋 Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def edit_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to edit: "))
        if 1 <= task_no <= len(tasks):
            new_task = input("Enter new task description: ")
            tasks[task_no - 1] = new_task
            print("✏️ Task updated successfully!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def delete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            tasks.pop(task_no - 1)
            print("🗑️ Task deleted successfully!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Main Program
while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.")
