"""
Test script to verify the todo application functionality works correctly
"""
from src.todo_app.services.task_service import TodoService
from src.todo_app.cli.cli import TodoCLI
import io
from contextlib import redirect_stdout

# Test the service directly to make sure it works
service = TodoService()

# Add a task
task = service.add_task("Test Task", "Test Description")
print(f"Added task: ID={task.id}, Title={task.title}, Description={task.description}, Status={task.status}")

# Get all tasks
tasks = service.get_all_tasks()
print(f"Total tasks: {len(tasks)}")
for task in tasks:
    print(f"  Task: ID={task.id}, Title={task.title}, Description={task.description}, Status={task.status}")

# Mark as complete
result = service.mark_complete(1)
print(f"Mark complete result: {result}")

# Check status after update
tasks = service.get_all_tasks()
for task in tasks:
    print(f"  After mark complete: ID={task.id}, Status={task.status}")

# Update task
updated_task = service.update_task(1, "Updated Title", "Updated Description")
print(f"Updated task: {updated_task}")

# Check after update
tasks = service.get_all_tasks()
for task in tasks:
    print(f"  After update: ID={task.id}, Title={task.title}, Description={task.description}")

# Test CLI commands using the same service instance
print("\n--- Testing CLI with same service instance ---")
cli = TodoCLI(service)

# Add another task via CLI
f = io.StringIO()
with redirect_stdout(f):
    cli.run(['add', 'CLI Task', 'CLI Description'])
output = f.getvalue()
print(f"CLI add output: {output.strip()}")

# List tasks via CLI using the same service
f = io.StringIO()
with redirect_stdout(f):
    cli.run(['list'])
output = f.getvalue()
print(f"CLI list output:\n{output}")