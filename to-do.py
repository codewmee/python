print("To-do list (store tasks in a list and allow add/remove/view)")




tasks = []

while True:
    print("\n1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == "2":
        task = input("Enter task to remove: ")
        if task in tasks:
            tasks.remove(task)
        else:
            print("Task not found")

    elif choice == "3":
        print("Your Tasks:")
        for t in tasks:
            print("-", t)

    elif choice == "4":
        break

    else:
        print("Invalid choice")