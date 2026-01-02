# Data Model: Console Todo App

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task, auto-generated as incrementing integer
- **title** (str): Required text representing the task title
- **description** (str): Optional text providing additional details about the task
- **status** (str): Task status, either "incomplete" (default) or "complete"

### Validation Rules
- **id**: Must be a positive integer, unique across all tasks
- **title**: Required, must not be empty or whitespace-only
- **description**: Optional, if provided must be a string
- **status**: Must be either "complete" or "incomplete" (case-sensitive)

### State Transitions
- **incomplete** → **complete**: When user marks task as complete
- **complete** → **incomplete**: When user marks task as incomplete

## Todo List Collection

### Attributes
- **tasks** (list): Collection of Task entities
- **next_id** (int): Counter for generating unique IDs for new tasks

### Operations
- **add_task(title, description)**: Creates new task with unique ID and "incomplete" status
- **get_all_tasks()**: Returns all tasks in the collection
- **get_task_by_id(id)**: Returns specific task or None if not found
- **update_task(id, title, description)**: Updates task details
- **delete_task(id)**: Removes task from collection
- **mark_complete(id)**: Changes task status to "complete"
- **mark_incomplete(id)**: Changes task status to "incomplete"

### Constraints
- All operations must maintain data integrity
- Task IDs must remain unique within the collection
- Operations on non-existent task IDs must handle gracefully with appropriate error response