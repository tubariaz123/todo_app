"""
Unit tests for the TodoService.
"""
import pytest
from src.todo_app.models.task import Task
from src.todo_app.services.task_service import TodoService


class TestTodoService:
    """Test cases for the TodoService."""

    def test_initial_state(self):
        """Test that TodoService starts with empty task list and ID counter at 1."""
        service = TodoService()
        assert len(service.get_all_tasks()) == 0
        assert service.get_next_id() == 1

    def test_add_task_basic(self):
        """Test adding a basic task."""
        service = TodoService()
        task = service.add_task("Test Task")

        assert len(service.get_all_tasks()) == 1
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.status == "incomplete"

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        service = TodoService()
        task = service.add_task("Test Task", "Test Description")

        assert len(service.get_all_tasks()) == 1
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == "incomplete"

    def test_add_multiple_tasks_unique_ids(self):
        """Test that multiple tasks get unique IDs."""
        service = TodoService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        tasks = service.get_all_tasks()
        assert len(tasks) == 3

    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 2

        # Verify that modifying the returned list doesn't affect internal storage
        tasks_copy = tasks.copy()
        tasks.clear()
        assert len(service.get_all_tasks()) == 2

    def test_get_task_by_id_found(self):
        """Test retrieving a task by ID when it exists."""
        service = TodoService()
        added_task = service.add_task("Test Task")

        retrieved_task = service.get_task_by_id(added_task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_task_by_id_not_found(self):
        """Test retrieving a task by ID when it doesn't exist."""
        service = TodoService()
        service.add_task("Test Task")

        retrieved_task = service.get_task_by_id(999)
        assert retrieved_task is None

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        service = TodoService()
        original_task = service.add_task("Original Title", "Original Description")

        updated_task = service.update_task(original_task.id, title="New Title")

        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.status == "incomplete"  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        service = TodoService()
        original_task = service.add_task("Original Title", "Original Description")

        updated_task = service.update_task(original_task.id, description="New Description")

        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"
        assert updated_task.status == "incomplete"  # Should remain unchanged

    def test_update_task_both_title_and_description(self):
        """Test updating both title and description of a task."""
        service = TodoService()
        original_task = service.add_task("Original Title", "Original Description")

        updated_task = service.update_task(original_task.id, title="New Title", description="New Description")

        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.status == "incomplete"  # Should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        service = TodoService()
        service.add_task("Test Task")

        result = service.update_task(999, title="New Title")
        assert result is None

    def test_update_task_invalid_title(self):
        """Test updating a task with an invalid title."""
        service = TodoService()
        original_task = service.add_task("Original Title")

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            service.update_task(original_task.id, title="")

        with pytest.raises(ValueError, match="Task title must be a string"):
            service.update_task(original_task.id, title=123)

    def test_delete_task_exists(self):
        """Test deleting a task that exists."""
        service = TodoService()
        task = service.add_task("Test Task")

        result = service.delete_task(task.id)
        assert result is True
        assert len(service.get_all_tasks()) == 0
        assert service.get_task_by_id(task.id) is None

    def test_delete_task_not_exists(self):
        """Test deleting a task that doesn't exist."""
        service = TodoService()
        service.add_task("Test Task")

        result = service.delete_task(999)
        assert result is False
        assert len(service.get_all_tasks()) == 1

    def test_mark_complete_task_exists(self):
        """Test marking a task as complete."""
        service = TodoService()
        task = service.add_task("Test Task")

        result = service.mark_complete(task.id)
        assert result is True
        assert task.status == "complete"

    def test_mark_complete_task_not_exists(self):
        """Test marking as complete a task that doesn't exist."""
        service = TodoService()
        service.add_task("Test Task")

        result = service.mark_complete(999)
        assert result is False

    def test_mark_incomplete_task_exists(self):
        """Test marking a task as incomplete."""
        service = TodoService()
        task = service.add_task("Test Task")
        service.mark_complete(task.id)  # First mark as complete
        assert task.status == "complete"  # Verify it's complete

        result = service.mark_incomplete(task.id)
        assert result is True
        assert task.status == "incomplete"

    def test_mark_incomplete_task_not_exists(self):
        """Test marking as incomplete a task that doesn't exist."""
        service = TodoService()
        service.add_task("Test Task")

        result = service.mark_incomplete(999)
        assert result is False

    def test_task_validation_after_update(self):
        """Test that task validation still works after updates."""
        service = TodoService()
        original_task = service.add_task("Original Title")

        # Update with valid values
        updated_task = service.update_task(original_task.id, title="New Valid Title")
        assert updated_task is not None

        # Attempt to update with invalid values should raise an error
        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            service.update_task(original_task.id, title="")