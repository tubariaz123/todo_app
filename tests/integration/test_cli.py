"""
Integration tests for the CLI commands.
"""
import sys
import io
from contextlib import redirect_stdout, redirect_stderr
import pytest
from src.todo_app.cli.cli import TodoCLI
from src.todo_app.services.task_service import TodoService


class TestCLIAddCommand:
    """Test cases for the 'add' CLI command."""

    def test_add_task_basic(self):
        """Test adding a basic task via CLI."""
        service = TodoService()
        cli = TodoCLI(service)

        # Capture stdout to check the output
        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['add', 'Test Task'])

        assert exit_code == 0
        assert f.getvalue().strip() == "Task added successfully with ID: 1"

        # Verify the task was actually added
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Test Task"
        assert tasks[0].description == ""
        assert tasks[0].status == "incomplete"

    def test_add_task_with_description(self):
        """Test adding a task with description via CLI."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['add', 'Test Task', 'Test Description'])

        assert exit_code == 0
        assert f.getvalue().strip() == "Task added successfully with ID: 1"

        # Verify the task was actually added
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Test Task"
        assert tasks[0].description == "Test Description"
        assert tasks[0].status == "incomplete"

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks via CLI."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add first task
        f1 = io.StringIO()
        with redirect_stdout(f1):
            exit_code1 = cli.run(['add', 'First Task'])
        assert exit_code1 == 0

        # Add second task
        f2 = io.StringIO()
        with redirect_stdout(f2):
            exit_code2 = cli.run(['add', 'Second Task'])
        assert exit_code2 == 0

        # Verify both tasks were added with unique IDs
        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[0].title == "First Task"
        assert tasks[1].id == 2
        assert tasks[1].title == "Second Task"

    def test_add_task_invalid_title_empty(self):
        """Test adding a task with empty title via CLI."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['add', ''])

        assert exit_code == 1
        assert "Error adding task" in f.getvalue()

    def test_add_task_invalid_title_whitespace_only(self):
        """Test adding a task with whitespace-only title via CLI."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['add', '   '])

        assert exit_code == 1
        assert "Error adding task" in f.getvalue()

    def test_add_task_acceptance_scenario_1(self):
        """Test acceptance scenario 1: `python todo.py add "Buy groceries"` creates task with unique ID."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['add', 'Buy groceries'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output.startswith("Task added successfully with ID:")

        # Verify the task was created with correct details
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].description == ""
        assert tasks[0].status == "incomplete"
        assert tasks[0].id == 1

    def test_add_task_acceptance_scenario_2(self):
        """Test acceptance scenario 2: `python todo.py add "Complete project" "Finish the documentation"` creates task with title, description, and unique ID."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['add', 'Complete project', 'Finish the documentation'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output.startswith("Task added successfully with ID:")

        # Verify the task was created with correct details
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Complete project"
        assert tasks[0].description == "Finish the documentation"
        assert tasks[0].status == "incomplete"
        assert tasks[0].id == 1


class TestCLIListCommand:
    """Test cases for the 'list' CLI command."""

    def test_list_empty_tasks(self):
        """Test listing when there are no tasks."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "No tasks found."

    def test_list_single_task(self):
        """Test listing a single task."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task', 'Test Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue()
        assert "ID" in output
        assert "Status" in output
        assert "Title" in output
        assert "Test Task" in output
        assert "Test Description" in output
        assert "○" in output  # Incomplete status

    def test_list_multiple_tasks(self):
        """Test listing multiple tasks."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add multiple tasks
        cli.run(['add', 'First Task', 'Description 1'])
        cli.run(['add', 'Second Task', 'Description 2'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue()
        assert "ID" in output
        assert "Status" in output
        assert "Title" in output
        assert "First Task" in output
        assert "Second Task" in output
        assert "Description 1" in output
        assert "Description 2" in output

    def test_list_tasks_with_completed_status(self):
        """Test listing tasks with different statuses."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task and mark it as complete
        cli.run(['add', 'Completed Task', 'Description'])
        cli.run(['complete', '1'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue()
        assert "✓" in output  # Complete status

    def test_list_acceptance_scenario_1(self):
        """Test acceptance scenario 1: `python todo.py list` displays all tasks with ID, title, description, and status."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add tasks
        cli.run(['add', 'Task 1', 'Description 1'])
        cli.run(['add', 'Task 2', 'Description 2'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue()
        assert "1" in output  # ID
        assert "2" in output  # ID
        assert "Task 1" in output  # Title
        assert "Task 2" in output  # Title
        assert "Description 1" in output  # Description
        assert "Description 2" in output  # Description
        assert "○" in output  # Status

    def test_list_acceptance_scenario_2(self):
        """Test acceptance scenario 2: `python todo.py list` shows appropriate message when no tasks exist."""
        service = TodoService()
        cli = TodoCLI(service)

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['list'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "No tasks found."


class TestCLICompleteIncompleteCommand:
    """Test cases for the 'complete' and 'incomplete' CLI commands."""

    def test_complete_task_exists(self):
        """Test marking a task as complete."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['complete', '1'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 marked as complete"

        # Verify the task status was updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].status == "complete"

    def test_complete_task_not_exists(self):
        """Test marking as complete a task that doesn't exist."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['complete', '999'])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "Task with ID 999 not found" in error_output

    def test_incomplete_task_exists(self):
        """Test marking a task as incomplete."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task and mark it as complete
        cli.run(['add', 'Test Task'])
        cli.run(['complete', '1'])

        # Verify it's complete
        tasks = service.get_all_tasks()
        assert tasks[0].status == "complete"

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['incomplete', '1'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 marked as incomplete"

        # Verify the task status was updated
        tasks = service.get_all_tasks()
        assert tasks[0].status == "incomplete"

    def test_incomplete_task_not_exists(self):
        """Test marking as incomplete a task that doesn't exist."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['incomplete', '999'])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "Task with ID 999 not found" in error_output

    def test_complete_acceptance_scenario_1(self):
        """Test acceptance scenario 1: `python todo.py complete 1` changes task 1 status to "complete"."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['complete', '1'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 marked as complete"

        # Verify the task status was updated to complete
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].status == "complete"

    def test_incomplete_acceptance_scenario_2(self):
        """Test acceptance scenario 2: `python todo.py incomplete 2` changes task 2 status to "incomplete"."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add two tasks, and mark the second as complete
        cli.run(['add', 'Task 1'])
        cli.run(['add', 'Task 2'])
        cli.run(['complete', '2'])

        # Verify task 2 is complete
        tasks = service.get_all_tasks()
        assert tasks[1].status == "complete"

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['incomplete', '2'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 2 marked as incomplete"

        # Verify the task status was updated to incomplete
        tasks = service.get_all_tasks()
        assert tasks[1].id == 2
        assert tasks[1].status == "incomplete"


class TestCLIUpdateCommand:
    """Test cases for the 'update' CLI command."""

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title', 'Original Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['update', '1', 'New Title'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 updated successfully"

        # Verify the task was updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "New Title"
        assert tasks[0].description == "Original Description"  # Should remain unchanged
        assert tasks[0].status == "incomplete"  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title', 'Original Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['update', '1', 'Original Title', 'New Description'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 updated successfully"

        # Verify the task was updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Original Title"  # Should remain unchanged
        assert tasks[0].description == "New Description"
        assert tasks[0].status == "incomplete"  # Should remain unchanged

    def test_update_task_both_title_and_description(self):
        """Test updating both title and description of a task."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title', 'Original Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['update', '1', 'New Title', 'New Description'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 updated successfully"

        # Verify the task was updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "New Title"
        assert tasks[0].description == "New Description"
        assert tasks[0].status == "incomplete"  # Should remain unchanged

    def test_update_task_not_exists(self):
        """Test updating a task that doesn't exist."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['update', '999', 'New Title'])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "Task with ID 999 not found" in error_output

    def test_update_task_invalid_title(self):
        """Test updating a task with an invalid title."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['update', '1', ''])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "Error updating task" in error_output

    def test_update_task_no_fields_provided(self):
        """Test updating a task without providing any fields."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['update', '1'])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "At least one field (title or description) must be provided for update" in error_output

    def test_update_acceptance_scenario_1(self):
        """Test acceptance scenario 1: `python todo.py update 1 "New title" "New description"` updates both title and description."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title', 'Original Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['update', '1', 'New title', 'New description'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 updated successfully"

        # Verify both title and description were updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "New title"
        assert tasks[0].description == "New description"

    def test_update_acceptance_scenario_2(self):
        """Test acceptance scenario 2: `python todo.py update 1 "New title"` updates only title, keeps original description."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Original Title', 'Original Description'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['update', '1', 'New title'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 updated successfully"

        # Verify only title was updated, description remains unchanged
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "New title"
        assert tasks[0].description == "Original Description"  # Should remain unchanged


class TestCLIDeleteCommand:
    """Test cases for the 'delete' CLI command."""

    def test_delete_task_exists(self):
        """Test deleting a task that exists."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['delete', '1'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 deleted successfully"

        # Verify the task was deleted
        tasks = service.get_all_tasks()
        assert len(tasks) == 0

    def test_delete_task_not_exists(self):
        """Test deleting a task that doesn't exist."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task first
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stderr(f):
            exit_code = cli.run(['delete', '999'])

        assert exit_code == 1
        error_output = f.getvalue().strip()
        assert "Task with ID 999 not found" in error_output

    def test_delete_task_multiple_tasks(self):
        """Test deleting a task when multiple tasks exist."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add multiple tasks
        cli.run(['add', 'Task 1'])
        cli.run(['add', 'Task 2'])
        cli.run(['add', 'Task 3'])

        # Verify all tasks exist
        tasks = service.get_all_tasks()
        assert len(tasks) == 3

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['delete', '2'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 2 deleted successfully"

        # Verify only task 2 was deleted
        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3

    def test_delete_acceptance_scenario_1(self):
        """Test acceptance scenario 1: `python todo.py delete 1` removes task 1 from system."""
        service = TodoService()
        cli = TodoCLI(service)

        # Add a task
        cli.run(['add', 'Test Task'])

        f = io.StringIO()
        with redirect_stdout(f):
            exit_code = cli.run(['delete', '1'])

        assert exit_code == 0
        output = f.getvalue().strip()
        assert output == "Task 1 deleted successfully"

        # Verify the task was removed from the system
        tasks = service.get_all_tasks()
        assert len(tasks) == 0

        # Verify the task no longer appears in the list
        f2 = io.StringIO()
        with redirect_stdout(f2):
            exit_code2 = cli.run(['list'])
        assert exit_code2 == 0
        list_output = f2.getvalue()
        assert "Test Task" not in list_output