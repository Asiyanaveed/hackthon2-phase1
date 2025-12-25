from src.my_cli_app.logic import (
    add_task,
    list_tasks,
    update_task,
    delete_task,
    toggle_task,
)

def main():
    while True:
        print("\nTodo Menu")
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark complete / incomplete")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
            print("Task added.")

        elif choice == "2":
            list_tasks()

        elif choice == "3":
            list_tasks()
            index = int(input("Enter task number to update: ")) - 1
            new_title = input("Enter new task title: ")
            update_task(index, new_title)
            print("Task updated.")

        elif choice == "4":
            list_tasks()
            index = int(input("Enter task number to delete: ")) - 1
            delete_task(index)
            print("Task deleted.")

        elif choice == "5":
            list_tasks()
            index = int(input("Enter task number to toggle status: ")) - 1
            toggle_task(index)
            print("Task status updated.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
