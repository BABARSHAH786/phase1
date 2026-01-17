"""
Task manager for the Todo Console App.

This module manages the core business logic for task operations as specified in the requirements.
"""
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