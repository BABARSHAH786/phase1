"""
Main module for the Todo Console App.

This module provides the user interface and main application loop as specified in the requirements.
"""
from task_manager import TaskManager
from utils import confirm_action
from typing import NoReturn


def display_menu() -> None:
    """
    Shows the main menu options to the user.

    This function prints all available operations that the user can perform.
    """
    print("\n" + "="*50)
    print("TODO APPLICATION - MAIN MENU")
    print("="*50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete/Incomplete")
    print("6. Exit")
    print("-"*50)


def get_user_choice() -> int:
    """
    Gets and validates user menu selection.

    Returns:
        Integer representing user's menu choice (1-6)
        
    Raises:
        ValueError: If input is not a valid integer between 1-6
    """
    try:
        choice = int(input("Enter your choice (1-6): "))
        if 1 <= choice <= 6:
            return choice
        else:
            raise ValueError("Choice must be between 1 and 6")
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError("Please enter a valid number")
        else:
            raise e


def handle_add_task(task_manager: TaskManager) -> None:
    """
    Handles the task addition flow interactively.

    Args:
        task_manager: Instance of TaskManager to perform operations
    """
    try:
        title = input("Enter task title: ").strip()
        desc_input = input("Enter task description (optional, press Enter to skip): ").strip()
        description = desc_input if desc_input else None
        
        task = task_manager.create_task(title, description)
        print(f"✓ Task added successfully! [ID: {task.id}]")
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_tasks(task_manager: TaskManager) -> None:
    """
    Handles displaying all tasks to the user.

    Args:
        task_manager: Instance of TaskManager to retrieve tasks
    """
    tasks = task_manager.get_all_tasks()
    
    if not tasks:
        print("No tasks yet. Add one to get started!")
        return
    
    print("\nYOUR TASKS:")
    for task in tasks:
        print(task.to_display_string())


def handle_update_task(task_manager: TaskManager) -> None:
    """
    Handles the task update flow interactively.

    Args:
        task_manager: Instance of TaskManager to perform operations
    """
    try:
        task_id = int(input("Enter task ID to update: "))
        task = task_manager.get_task_by_id(task_id)
        
        if not task:
            print(f"Error: Task {task_id} not found")
            return
        
        print(f"Current title: {task.title}")
        new_title = input("Enter new title (press Enter to keep current): ").strip()
        
        print(f"Current description: {task.description or 'None'}")
        new_desc = input("Enter new description (press Enter to keep current): ").strip()
        
        # Use existing values if user pressed Enter
        if not new_title:
            new_title = task.title
        if not new_desc:
            new_desc = task.description if task.description is not None else None
        elif new_desc.lower() == 'none':
            new_desc = None
            
        # Check if anything actually changed
        if new_title == task.title and new_desc == task.description:
            print("No changes made.")
            return
            
        updated_task = task_manager.update_task(task_id, new_title, new_desc)
        if updated_task:
            print(f"✓ Task {task_id} updated successfully!")
        else:
            print(f"Error: Failed to update task {task_id}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_delete_task(task_manager: TaskManager) -> None:
    """
    Handles the task deletion flow with confirmation.

    Args:
        task_manager: Instance of TaskManager to perform operations
    """
    try:
        task_id = int(input("Enter task ID to delete: "))
        task = task_manager.get_task_by_id(task_id)
        
        if not task:
            print(f"Error: Task {task_id} not found")
            return
            
        confirm = input(f"Delete '{task.title}'? (y/n): ").lower()
        if confirm == 'y':
            success = task_manager.delete_task(task_id)
            if success:
                print(f"✓ Task {task_id} deleted successfully!")
            else:
                print(f"Error: Failed to delete task {task_id}")
        else:
            print("Deletion cancelled.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_mark_complete(task_manager: TaskManager) -> None:
    """
    Handles toggling task completion status.

    Args:
        task_manager: Instance of TaskManager to perform operations
    """
    try:
        task_id = int(input("Enter task ID to mark as complete/incomplete: "))
        task = task_manager.get_task_by_id(task_id)
        
        if not task:
            print(f"Error: Task {task_id} not found")
            return
            
        updated_task = task_manager.toggle_task_status(task_id)
        if updated_task:
            status = "completed" if updated_task.completed else "pending"
            print(f"✓ Task {task_id} marked as {status}!")
        else:
            print(f"Error: Failed to update task {task_id}")
    except ValueError as e:
        print(f"Error: {e}")


def main() -> NoReturn:
    """
    Main program loop that drives the application.

    Initializes the task manager and continuously prompts the user for actions
    until they choose to exit.
    """
    print("Welcome to the Todo Application!")
    task_manager = TaskManager()

    while True:
        display_menu()
        try:
            choice = get_user_choice()

            if choice == 1:
                handle_add_task(task_manager)
            elif choice == 2:
                handle_view_tasks(task_manager)
            elif choice == 3:
                handle_update_task(task_manager)
            elif choice == 4:
                handle_delete_task(task_manager)
            elif choice == 5:
                handle_mark_complete(task_manager)
            elif choice == 6:
                print("Goodbye!")
                break
        except ValueError as e:
            print(f"Error: {e}")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()