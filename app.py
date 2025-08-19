import csv
import os

# Global list to store todos
todos = []

def add_one_task(title):
    """Add a single task to the todo list"""
    todos.append(title)
    print(f"Task '{title}' added successfully!")

def print_list():
    """Print all tasks in the current list"""
    if not todos:
        print("No tasks in your todo list.")
        return
    
    print("\nYour Todo List:")
    for i, task in enumerate(todos, 1):
        print(f"{i}. {task}")
    print()

def delete_task(number_to_delete):
    """Delete a task by its position number"""
    try:
        # Convert to 0-based index
        index = int(number_to_delete) - 1
        
        if 0 <= index < len(todos):
            removed_task = todos.pop(index)
            print(f"Task '{removed_task}' deleted successfully!")
        else:
            print("Invalid task number. Please check your list and try again.")
    except ValueError:
        print("Please enter a valid number.")

def save_todos():
    """Save todos to todos.csv file"""
    try:
        with open('todos.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Task'])  # Header
            for todo in todos:
                writer.writerow([todo])
        print("Todos saved to todos.csv successfully!")
    except Exception as e:
        print(f"Error saving todos: {e}")

def load_todos():
    """Load todos from todos.csv file"""
    global todos
    try:
        if os.path.exists('todos.csv'):
            with open('todos.csv', 'r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                todos = [row[0] for row in reader if row]  # Load tasks, skip empty rows
            print(f"Loaded {len(todos)} todos from todos.csv")
        else:
            print("No todos.csv file found. Starting with empty list.")
    except Exception as e:
        print(f"Error loading todos: {e}")

def main():
    """Main function to run the CLI application"""
    # Load existing todos when starting
    load_todos()
    
    while True:
        print("\nChoose an option:")
        print("1. Add one task")
        print("2. Delete a task")
        print("3. Print the current list of tasks")
        print("4. Save to todos.csv")
        print("5. Load from todos.csv")
        print("6. Exit")
        
        choice = input("\nWhat is your choice? ").strip()
        
        if choice == "1":
            task = input("What is your task title? ").strip()
            if task:
                add_one_task(task)
            else:
                print("Task title cannot be empty.")
        
        elif choice == "2":
            if not todos:
                print("No tasks to delete.")
            else:
                print_list()
                task_num = input("Which task number do you want to delete? ").strip()
                delete_task(task_num)
        
        elif choice == "3":
            print_list()
        
        elif choice == "4":
            save_todos()
        
        elif choice == "5":
            load_todos()
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please select a number from 1-6.")

if __name__ == "__main__":
    main()