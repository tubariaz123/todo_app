# CLI Command Contracts: Console Todo App

## Command Structure
All commands follow the pattern: `python todo.py <command> [arguments]`

## Add Command
**Command**: `add`
**Arguments**: `title` (required), `description` (optional)
**Usage**: `python todo.py add "task title" ["task description"]`
**Success Response**:
- Creates new task with unique ID
- Sets status to "incomplete"
- Returns: "Task added successfully with ID: {id}"
**Error Responses**:
- If title is empty: "Error: Title cannot be empty"
- If invalid arguments: "Error: Invalid arguments provided"

## List Command
**Command**: `list`
**Arguments**: None
**Usage**: `python todo.py list`
**Success Response**:
- Returns formatted list of all tasks
- Format: "ID | Title | Description | Status"
- Example:
  ```
  ID | Title | Description | Status
  1  | Buy groceries | Milk and bread | incomplete
  2  | Complete project | Final documentation | complete
  ```
- If no tasks: "No tasks found"

## Update Command
**Command**: `update`
**Arguments**: `id` (required), `title` (required), `description` (optional)
**Usage**: `python todo.py update <id> "new title" ["new description"]`
**Success Response**:
- Updates task with specified ID
- Returns: "Task {id} updated successfully"
**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"
- If title is empty: "Error: Title cannot be empty"
- If invalid arguments: "Error: Invalid arguments provided"

## Delete Command
**Command**: `delete`
**Arguments**: `id` (required)
**Usage**: `python todo.py delete <id>`
**Success Response**:
- Removes task with specified ID
- Returns: "Task {id} deleted successfully"
**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"
- If invalid arguments: "Error: Invalid arguments provided"

## Complete Command
**Command**: `complete`
**Arguments**: `id` (required)
**Usage**: `python todo.py complete <id>`
**Success Response**:
- Changes task status to "complete"
- Returns: "Task {id} marked as complete"
**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"
- If invalid arguments: "Error: Invalid arguments provided"

## Incomplete Command
**Command**: `incomplete`
**Arguments**: `id` (required)
**Usage**: `python todo.py incomplete <id>`
**Success Response**:
- Changes task status to "incomplete"
- Returns: "Task {id} marked as incomplete"
**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"
- If invalid arguments: "Error: Invalid arguments provided"

## Help Command
**Command**: `help` or `--help` or `-h`
**Arguments**: None
**Usage**: `python todo.py help` or `python todo.py --help`
**Success Response**:
- Displays help information for all commands
- Shows usage examples