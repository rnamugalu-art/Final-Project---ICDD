tasks = []


def add_task():
    while True:
        title = input("Enter a title (1–30 characters): ").strip()

        if 1 <= len(title) <= 30:
            break

        print("The title must be between 1 and 30 characters. Try again.")

    description = input("Enter a description: ")

    task = {
        "title": title,
        "description": description,
        "completed": False
    }

    tasks.append(task)
    print("Task added!")


def show_tasks():
    if len(tasks) == 0:
        print("There are no tasks yet.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{number}. {task['title']} - {status}")
        print(f"   {task['description']}")


def edit_task():
    if len(tasks) == 0:
        print("There are no tasks to edit.")
        return

    show_tasks()

    while True:
        number = input("Enter the task number to edit: ")

        if number.isdigit() and 1 <= int(number) <= len(tasks):
            task = tasks[int(number) - 1]
            break

        print("Please enter a number from the task list.")

    print("\nWhat would you like to edit?")
    print("1. Title")
    print("2. Description")
    print("3. Completed status")

    while True:
        choice = input("Choose 1, 2, or 3: ")

        if choice in ["1", "2", "3"]:
            break

        print("Please choose 1, 2, or 3.")

    if choice == "1":
        while True:
            new_title = input("Enter the new title (1–30 characters): ").strip()

            if 1 <= len(new_title) <= 30:
                task["title"] = new_title
                print("Title updated!")
                break

            print("The title must be between 1 and 30 characters. Try again.")

    elif choice == "2":
        task["description"] = input("Enter the new description: ")
        print("Description updated!")

    else:
        while True:
            answer = input("Is the task completed? (yes/no): ").lower()

            if answer == "yes":
                task["completed"] = True
                print("Task marked as completed!")
                break
            elif answer == "no":
                task["completed"] = False
                print("Task marked as pending.")
                break
            else:
                print("Please type yes or no.")


def remove_task():
    if len(tasks) == 0:
        print("There are no tasks to remove.")
        return

    show_tasks()

    while True:
        number = input("Enter the task number to remove: ")

        if number.isdigit() and 1 <= int(number) <= len(tasks):
            removed_task = tasks.pop(int(number) - 1)
            print(f"{removed_task['title']} was removed.")
            break

        print("Please enter a number from the task list.")


while True:
    print("\nTO-DO LIST")
    print("1. Add a task")
    print("2. Show tasks")
    print("3. Edit a task")
    print("4. Remove a task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please choose a number from 1 to 5.")
