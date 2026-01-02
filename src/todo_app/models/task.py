"""
Task model for the console todo application.

This module defines the Task entity with its attributes and validation logic.
"""
from typing import Optional


class Task:
    """
    Represents a single todo item with attributes ID, title, description, and status.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Required text representing the task title
        description (str): Optional text providing additional details about the task
        status (str): Task status, either "incomplete" (default) or "complete"
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None, status: str = "incomplete"):
        """
        Initialize a Task instance.

        Args:
            id: Unique identifier for the task (positive integer)
            title: Required task title (non-empty, non-whitespace)
            description: Optional task description
            status: Task status, either "complete" or "incomplete" (case-sensitive)

        Raises:
            ValueError: If validation rules are violated
        """
        self.id = id
        self.title = title
        self.description = description if description is not None else ""
        self.status = status

        # Validate the task attributes
        self._validate()

    def _validate(self):
        """Validate task attributes according to the data model rules."""
        # Validate ID: Must be a positive integer
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {self.id}")

        # Validate title: Required, must not be empty or whitespace-only
        if not isinstance(self.title, str):
            raise ValueError(f"Task title must be a string, got {type(self.title)}")
        if not self.title or not self.title.strip():
            raise ValueError(f"Task title cannot be empty or whitespace-only")

        # Validate description: Optional, if provided must be a string
        if self.description is not None and not isinstance(self.description, str):
            raise ValueError(f"Task description must be a string, got {type(self.description)}")

        # Validate status: Must be either "complete" or "incomplete" (case-sensitive)
        if self.status not in ["complete", "incomplete"]:
            raise ValueError(f"Task status must be 'complete' or 'incomplete', got '{self.status}'")

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', status='{self.status}')"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.status == other.status)

    def to_dict(self):
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description"),
            status=data.get("status", "incomplete")
        )