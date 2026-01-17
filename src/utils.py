"""
Utility functions for the Todo Console App.

This module contains validation and formatting functions as specified in the requirements.
"""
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
        [x] for completed, [ ] for pending
    """
    return "[x]" if completed else "[ ]"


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