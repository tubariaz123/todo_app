"""
TodoService for the console todo application.

This module provides the business logic for managing tasks with file-based persistence.
"""
import json
import os
from typing import List, Optional
from ..models.task import Task


class TodoService:
    """
    Service class for managing tasks with file-based storage.

    The service maintains a collection of tasks and provides operations to
    add, retrieve, update, and delete tasks according to the data model.
    """

    def __init__(self, storage_file: str = "tasks.json"):
        """
        Initialize the TodoService with a storage file.

        Args:
            storage_file: Path to the file where tasks will be stored
        """
        self.storage_file = storage_file
        self._tasks = []  # List of Task entities
        self._next_id = 1  # Counter for generating unique IDs for new tasks
        self._load_from_file()

    def _load_from_file(self):
        """
        Load tasks from the storage file.
        """
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    tasks_data = data.get('tasks', [])
                    self._tasks = []
                    for task_data in tasks_data:
                        # Create Task instance from dict
                        task = Task(
                            id=task_data['id'],
                            title=task_data['title'],
                            description=task_data.get('description'),
                            status=task_data.get('status', 'incomplete')
                        )
                        self._tasks.append(task)

                    self._next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, KeyError, TypeError):
                # If there's an error loading the file, start with empty tasks
                self._tasks = []
                self._next_id = 1
        else:
            self._tasks = []
            self._next_id = 1

    def _save_to_file(self):
        """
        Save tasks to the storage file.
        """
        data = {
            'tasks': [
                {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description,
                    'status': task.status
                } for task in self._tasks
            ],
            'next_id': self._next_id
        }
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Creates new task with unique ID and "incomplete" status.

        Args:
            title: Required task title
            description: Optional task description

        Returns:
            Task: The newly created Task instance

        Raises:
            ValueError: If title validation fails
        """
        # Validate title before creating task
        if not isinstance(title, str):
            raise ValueError(f"Task title must be a string, got {type(title)}")
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Create task with unique ID and default status
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status="incomplete"
        )

        # Add task to collection
        self._tasks.append(task)

        # Increment ID counter for next task
        self._next_id += 1

        # Persist to file
        self._save_to_file()

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the collection.

        Returns:
            List[Task]: A list of all Task instances
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, id: int) -> Optional[Task]:
        """
        Returns specific task or None if not found.

        Args:
            id: The unique identifier of the task to retrieve

        Returns:
            Task or None: The Task instance if found, None otherwise
        """
        for task in self._tasks:
            if task.id == id:
                return task
        return None

    def update_task(self, id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Updates task details.

        Args:
            id: The unique identifier of the task to update
            title: Optional new title (if provided, replaces existing title)
            description: Optional new description (if provided, replaces existing description)

        Returns:
            Task or None: The updated Task instance if found, None if task doesn't exist

        Raises:
            ValueError: If title validation fails
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()

        task = self.get_task_by_id(id)
        if task is None:
            return None

        # If title is provided, validate it
        if title is not None:
            if not isinstance(title, str):
                raise ValueError(f"Task title must be a string, got {type(title)}")
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty or whitespace-only")
            task.title = title

        # If description is provided, validate it
        if description is not None:
            if not isinstance(description, str):
                raise ValueError(f"Task description must be a string, got {type(description)}")
            task.description = description

        # Re-validate the task after updates
        task._validate()

        # Persist to file
        self._save_to_file()

        return task

    def delete_task(self, id: int) -> bool:
        """
        Removes task from collection.

        Args:
            id: The unique identifier of the task to delete

        Returns:
            bool: True if task was found and deleted, False if task didn't exist
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()

        task = self.get_task_by_id(id)
        if task is None:
            return False

        self._tasks.remove(task)

        # Persist to file
        self._save_to_file()

        return True

    def mark_complete(self, id: int) -> bool:
        """
        Changes task status to "complete".

        Args:
            id: The unique identifier of the task to mark as complete

        Returns:
            bool: True if task was found and updated, False if task didn't exist
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()

        task = self.get_task_by_id(id)
        if task is None:
            return False

        task.status = "complete"

        # Persist to file
        self._save_to_file()

        return True

    def mark_incomplete(self, id: int) -> bool:
        """
        Changes task status to "incomplete".

        Args:
            id: The unique identifier of the task to mark as incomplete

        Returns:
            bool: True if task was found and updated, False if task didn't exist
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()

        task = self.get_task_by_id(id)
        if task is None:
            return False

        task.status = "incomplete"

        # Persist to file
        self._save_to_file()

        return True

    def get_next_id(self) -> int:
        """
        Get the next ID that will be assigned to a new task.

        Returns:
            int: The next available ID
        """
        # Reload from file to ensure we have the latest data
        self._load_from_file()
        return self._next_id