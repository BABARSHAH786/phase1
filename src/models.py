"""
Task data model for the Todo Console App.

This module defines the Task dataclass as specified in the requirements.
"""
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
        status_icon = "[x]" if self.completed else "[ ]"
        timestamp = self.created_at.strftime("%Y-%m-%d %H:%M")
        result = f"[{self.id}] {status_icon} {self.title} (Created: {timestamp})"
        
        if self.description:
            result += f"\n    Description: {self.description}"
        
        if self.updated_at:
            updated_timestamp = self.updated_at.strftime("%Y-%m-%d %H:%M")
            result += f"\n    Last updated: {updated_timestamp}"
        
        return result