"""
Unit tests for the Task model.
"""
import pytest
from src.todo_app.models.task import Task


class TestTask:
    """Test cases for the Task model."""

    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(id=1, title="Test Task", description="Test Description", status="incomplete")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == "incomplete"

    def test_task_creation_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.status == "incomplete"

    def test_task_creation_complete_status(self):
        """Test creating a task with complete status."""
        task = Task(id=1, title="Test Task", status="complete")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.status == "complete"

    def test_task_id_positive_integer(self):
        """Test that ID must be a positive integer."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=0, title="Test Task")

        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=-1, title="Test Task")

    def test_task_title_required(self):
        """Test that title is required and cannot be empty."""
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(id=1, title="")

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(id=1, title="   ")

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(id=1, title="\t\n")

    def test_task_title_must_be_string(self):
        """Test that title must be a string."""
        with pytest.raises(ValueError, match="Task title must be a string"):
            Task(id=1, title=123)

        with pytest.raises(ValueError, match="Task title must be a string"):
            Task(id=1, title=None)

    def test_task_description_optional(self):
        """Test that description is optional."""
        task = Task(id=1, title="Test Task", description=None)
        assert task.description == ""

        task = Task(id=1, title="Test Task", description="")
        assert task.description == ""

        task = Task(id=1, title="Test Task", description="Valid description")
        assert task.description == "Valid description"

    def test_task_description_must_be_string(self):
        """Test that description must be a string if provided."""
        with pytest.raises(ValueError, match="Task description must be a string"):
            Task(id=1, title="Test Task", description=123)

    def test_task_status_valid_values(self):
        """Test that status must be either 'complete' or 'incomplete'."""
        task = Task(id=1, title="Test Task", status="complete")
        assert task.status == "complete"

        task = Task(id=1, title="Test Task", status="incomplete")
        assert task.status == "incomplete"

        with pytest.raises(ValueError, match="Task status must be 'complete' or 'incomplete'"):
            Task(id=1, title="Test Task", status="invalid")

        with pytest.raises(ValueError, match="Task status must be 'complete' or 'incomplete'"):
            Task(id=1, title="Test Task", status="COMPLETE")

        with pytest.raises(ValueError, match="Task status must be 'complete' or 'incomplete'"):
            Task(id=1, title="Test Task", status="INCOMPLETE")

    def test_task_repr(self):
        """Test the string representation of a task."""
        task = Task(id=1, title="Test Task", description="Test Description", status="complete")
        repr_str = repr(task)
        assert "Task(id=1" in repr_str
        assert "title='Test Task'" in repr_str
        assert "description='Test Description'" in repr_str
        assert "status='complete'" in repr_str

    def test_task_equality(self):
        """Test equality comparison between tasks."""
        task1 = Task(id=1, title="Test Task", description="Test Description", status="complete")
        task2 = Task(id=1, title="Test Task", description="Test Description", status="complete")
        task3 = Task(id=2, title="Test Task", description="Test Description", status="complete")

        assert task1 == task2
        assert task1 != task3
        assert task1 != "not a task"

    def test_to_dict_and_from_dict(self):
        """Test serialization and deserialization of tasks."""
        original_task = Task(id=1, title="Test Task", description="Test Description", status="complete")
        task_dict = original_task.to_dict()

        assert task_dict == {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "status": "complete"
        }

        restored_task = Task.from_dict(task_dict)
        assert restored_task == original_task

    def test_from_dict_with_missing_status(self):
        """Test creating a task from dict with missing status (should default to incomplete)."""
        task_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description"
        }

        task = Task.from_dict(task_dict)
        assert task.status == "incomplete"