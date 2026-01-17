# Implementation Plan: Task CRUD Operations

## Technical Context

**System Type**: Console application
**Storage**: In-memory Python list
**Pattern**: Layered architecture
**Components**: UI, Business Logic, Data Model, Utils
**Constitution Compliance**: Following AGENTS.md standards

**Unknowns**: 
- Specific Python version requirements beyond 3.13+ (NEEDS CLARIFICATION)
- Error handling patterns beyond basic exceptions (NEEDS CLARIFICATION)

## Constitution Check

Based on AGENTS.md constitution:
- ✅ Spec-Driven Development: Following specification in specs/features/task-crud.md
- ✅ Simplicity and Readability: Planning modular, clear components
- ✅ Type Safety: Using type hints in all function signatures
- ✅ Error Handling: Planning validation and error recovery
- ✅ User-Friendly Messages: Planning clear UI prompts and confirmations

## Gates

### Prerequisites
- [x] Feature specification exists (specs/features/task-crud.md)
- [x] Constitution file exists (AGENTS.md)
- [x] Project structure defined in constitution
- [x] Core principles understood

### Design Compliance
- [x] Technical constraints followed (Python 3.13+, standard library only)
- [x] Data model matches specification
- [x] Component architecture aligns with principles
- [x] Error handling strategy defined

## Phase 0: Outline & Research

### Research Tasks

#### Resolved Unknowns:

1. **Python Version**: The constitution specifies Python 3.13+ which is the latest stable version as of late 2024.
2. **Error Handling Pattern**: Following the pattern described in AGENTS.md - catch exceptions at UI layer, provide meaningful messages, allow retry without crashing.

## Phase 1: Design & Contracts

### Data Model (data-model.md)

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Unique identifier (auto-incremented)
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)
        completed: Boolean indicating completion status
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated (or None initially)
    """
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    def to_display_string(self) -> str:
        """
        Format the task for display in the console interface.
        
        Returns:
            Formatted string representation of the task
        """
        status_icon = "✓" if self.completed else "⬜"
        timestamp = self.created_at.strftime("%Y-%m-%d %H:%M")
        result = f"[{self.id}] {status_icon} {self.title} (Created: {timestamp})"
        
        if self.description:
            result += f"\n    Description: {self.description}"
        
        if self.updated_at:
            updated_timestamp = self.updated_at.strftime("%Y-%m-%d %H:%M")
            result += f"\n    Last updated: {updated_timestamp}"
        
        return result
```

### Component Breakdown

#### Component 1: UI Layer (main.py)

```python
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

def handle_add_task(task_manager) -> None:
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

def handle_view_tasks(task_manager) -> None:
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

def handle_update_task(task_manager) -> None:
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
        print(f"✓ Task {task_id} updated successfully!")
    except ValueError as e:
        print(f"Error: {e}")

def handle_delete_task(task_manager) -> None:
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

def handle_mark_complete(task_manager) -> None:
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
        status = "completed" if updated_task.completed else "pending"
        print(f"✓ Task {task_id} marked as {status}!")
    except ValueError as e:
        print(f"Error: {e}")

def main() -> None:
    """
    Main program loop that drives the application.
    
    Initializes the task manager and continuously prompts the user for actions
    until they choose to exit.
    """
    from task_manager import TaskManager
    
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
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
```

#### Component 2: Business Logic (task_manager.py)

```python
from models import Task
from utils import validate_title, validate_description
from datetime import datetime
from typing import List, Optional

class TaskManager:
    """
    Manages the core business logic for task operations.
    
    Handles CRUD operations on tasks with validation and persistence to memory.
    """
    
    def __init__(self) -> None:
        """Initialize the task manager with empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1
    
    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with provided details.
        
        Args:
            title: Task title (1-200 characters)
            description: Optional description (max 1000 characters)
            
        Returns:
            Created Task object with generated ID and timestamps
            
        Raises:
            ValueError: If title validation fails
        """
        validated_title = validate_title(title)
        validated_description = validate_description(description)
        
        task = Task(
            id=self._next_id,
            title=validated_title,
            description=validated_description,
            completed=False,
            created_at=datetime.now(),
            updated_at=None
        )
        
        # Increment ID for next task
        self._next_id += 1
        
        # Add to tasks list
        self._tasks.append(task)
        
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            List of all tasks in the system, ordered by creation
        """
        return self._tasks.copy()  # Return copy to prevent external modification
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Update an existing task with new details.
        
        Args:
            task_id: ID of the task to update
            title: New title (optional, use existing if None)
            description: New description (optional, use existing if None)
            
        Returns:
            Updated Task object if successful, None if task not found
            
        Raises:
            ValueError: If title validation fails
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None
            
        # Update title if provided
        if title is not None:
            task.title = validate_title(title)
            
        # Update description if provided
        if description is not None:
            task.description = validate_description(description)
            
        # Update timestamp
        task.updated_at = datetime.now()
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: ID of the task to delete
            
        Returns:
            True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False
    
    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id: ID of the task to update
            
        Returns:
            Updated Task object if successful, None if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            task.updated_at = datetime.now()
            return task
        return None
```

#### Component 3: Data Model (models.py)

(As defined above in the Data Model section)

#### Component 4: Utilities (utils.py)

```python
import re
from typing import Optional
from models import Task

def validate_title(title: str) -> str:
    """
    Validate task title according to requirements.
    
    Args:
        title: Title to validate
        
    Returns:
        Validated title with whitespace trimmed
        
    Raises:
        ValueError: If title doesn't meet validation requirements
    """
    if not title:
        raise ValueError("Title is required")
    
    # Trim whitespace
    title = title.strip()
    
    if len(title) < 1:
        raise ValueError("Title cannot be empty after trimming")
    
    if len(title) > 200:
        raise ValueError("Title must be 1-200 characters")
    
    return title

def validate_description(desc: Optional[str]) -> Optional[str]:
    """
    Validate task description according to requirements.
    
    Args:
        desc: Description to validate (can be None)
        
    Returns:
        Validated description or None if input was None or empty string
        
    Raises:
        ValueError: If description exceeds length limit
    """
    if desc is None:
        return None
        
    # If desc is an empty string after stripping, return None
    if not desc.strip():
        return None
    
    if len(desc) > 1000:
        raise ValueError("Description cannot exceed 1000 characters")
    
    return desc.strip()

def format_task_display(task: Task) -> str:
    """
    Format a task for display in the console interface.
    
    Args:
        task: The task to format
        
    Returns:
        Formatted string representation of the task
    """
    return task.to_display_string()

def get_status_icon(completed: bool) -> str:
    """
    Get the appropriate icon for task completion status.
    
    Args:
        completed: Boolean indicating if task is completed
        
    Returns:
        ✓ for completed, ⬜ for pending
    """
    return "✓" if completed else "⬜"

def confirm_action(prompt: str) -> bool:
    """
    Get confirmation from user for potentially destructive actions.
    
    Args:
        prompt: Confirmation prompt to show to user
        
    Returns:
        True if user confirms (enters 'y'), False otherwise
    """
    response = input(f"{prompt} (y/n): ").lower().strip()
    return response == 'y'
```

### Data Flow

#### Add Task:
User input → validate_title() → create_task() → Task object → Add to list → Confirm

#### View Tasks:
User input → get_all_tasks() → Format each task → Display

#### Update Task:
User input → get_task_by_id() → Validate → update_task() → Confirm

#### Delete Task:
User input → get_task_by_id() → Confirm prompt → delete_task() → Confirm

#### Mark Complete:
User input → get_task_by_id() → toggle_task_status() → Confirm

### Module Dependencies
```
models.py (no imports) 
↑ 
utils.py (imports models) 
↑ 
task_manager.py (imports models, utils) 
↑ 
main.py (imports all)
```

### Error Handling Strategy

- Validation layer raises ValueError
- Business logic returns None for not found
- UI layer catches errors and displays messages
- Allow retry without crashing

## Phase 2: Implementation Tasks

(To be continued in tasks.md)

## Quickstart Guide

(To be continued in quickstart.md)