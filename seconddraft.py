tasks = []


def add_task():
    title = input("Enter a title (1–30 characters): ").strip()

    if len(title) < 1 or len(title) > 30:
        print("Please use a title that is 1–30 characters long.")
        return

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
    for number, task in enumerate(tasks, start=1):  #This line goes through the tasks one at a time
# also tasks is the list of tasks.
# task is the current task being handled.
# number is its position in the list, starting at 1.


        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(str(number) + ". " + task["title"] + " - " + status)
        print("   " + task["description"])


def edit_task():
    show_tasks()

    if len(tasks) == 0:
        return

    number = input("Enter the task number to edit: ")

    if not number.isdigit():    #checks whether the text in number contains only digits (0–9)
        print("Please enter a number.")
        return

    number = int(number)

    if number < 1 or number > len(tasks):
        print("That task number does not exist.")
        return

    task = tasks[number - 1]

    print("What would you like to edit?")
    print("1. Title")
    print("2. Description")
    print("3. Completed status")

    choice = input("Choose 1, 2, or 3: ")

    if choice == "1":
        new_title = input("Enter the new title (1–30 characters): ").strip()

        if len(new_title) < 1 or len(new_title) > 30:
            print("Please use a title that is 1–30 characters long.")
        else:
            task["title"] = new_title
            print("Title updated!")

    elif choice == "2":
        task["description"] = input("Enter the new description: ")
        print("Description updated!")

    elif choice == "3":
        answer = input("Is the task completed? (yes/no): ").lower()

        if answer == "yes":
            task["completed"] = True
            print("Task marked as completed!")
        elif answer == "no":
            task["completed"] = False
            print("Task marked as pending.")
        else:
            print("Please enter yes or no.")

    else:
        print("Please choose 1, 2, or 3.")


def remove_task():
    show_tasks()

    if len(tasks) == 0:
        return

    number = input("Enter the task number to remove: ")

    if not number.isdigit():
        print("Please enter a number.")
        return

    number = int(number)

    if number < 1 or number > len(tasks):
        print("That task number does not exist.")
        return

    removed_task = tasks.pop(number - 1)
    print(removed_task["title"] + " was removed.")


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
