# TASK:1- TO DO LIST

tasks = []


def show_menu():
    print("\n*******TO-DO LIST*******")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")


def add_task():
    task = input("Enter new task: ")
    if task.strip() == "":
        print("Task cannot be empty")
        return

    tasks.append([task, "Pending"])
    print("Task Added Successfully")


def view_tasks():
    if not tasks:
        print("No Tasks Available")
        return

    print("\nYour Tasks:")
    for i in range(len(tasks)):
        print(i + 1, ".", tasks[i][0], "-", tasks[i][1])


def update_task():
    if not tasks:
        print("No Tasks Available")
        return

    view_tasks()

    try:
        num = int(input("Enter task number to update: "))

        if 1 <= num <= len(tasks):
            new_task = input("Enter updated task: ")
            tasks[num - 1][0] = new_task
            print("Task Updated Successfully")
        else:
            print("Invalid Task Number")

    except ValueError:
        print("Please enter a valid number")


def delete_task():
    if not tasks:
        print("No Tasks Available")
        return

    view_tasks()

    try:
        num = int(input("Enter task number to delete: "))

        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task Deleted Successfully")
        else:
            print("Invalid Task Number")

    except ValueError:
        print("Please enter a valid number")


def complete_task():
    if not tasks:
        print("No Tasks Available")
        return

    view_tasks()

    try:
        num = int(input("Enter completed task number: "))

        if 1 <= num <= len(tasks):
            tasks[num - 1][1] = "Completed"
            print("Task Marked as Completed")
        else:
            print("Invalid Task Number")

    except ValueError:
        print("Please enter a valid number")


while True:
    show_menu()

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_task()

        elif choice == 2:
            view_tasks()

        elif choice == 3:
            update_task()

        elif choice == 4:
            delete_task()

        elif choice == 5:
            complete_task()

        elif choice == 6:
            print("Thank You For Using To-Do List App")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number")
