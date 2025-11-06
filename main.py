from modules.data_io import load_tasks, save_tasks
from modules.display import list_tasks 
from tasks_functions import add_task, complete_task, delete_task

def ask_int(prompt):
    while True:
        val = input(prompt)
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")

def main():
    tasks = load_tasks()
    while True:
        print("\nTask Manager")
        print("1. List Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            sort_by = input("Sort by (priority/due/id): ").strip().lower()
            only = input("Filter (all/completed/pending): ").strip().lower()
            list_tasks(tasks, sort_by=sort_by, only=only)
        elif choice == "2":
            title = input("Task Title: ")
            priority = ask_int("Task Priority (integer): ")
            due = input("Due Date (YYYY-MM-DD) or leave blank: ").strip() or None
            add_task(tasks, title, priority, due)
            save_tasks(tasks)
            print("Task added.")
        elif choice == "3":
            task_id = ask_int("Enter Task ID to complete: ")
            if complete_task(tasks, task_id):
                save_tasks(tasks)
                print("Task marked as completed.")
            else:
                print("Task ID not found.")
        elif choice == "4":
            task_id = ask_int("Enter Task ID to delete: ")
            if delete_task(tasks, task_id):
                save_tasks(tasks)
                print("Task deleted.")
            else:
                print("Task ID not found.")
        elif choice == "5":
            print("Exiting Task Manager.")
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    main()