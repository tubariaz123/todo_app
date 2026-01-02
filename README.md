# Console Todo App

A command-line interface todo application that allows users to manage tasks in memory.

## Features

- Add new tasks with titles and descriptions
- View all tasks with their status
- Update task details
- Mark tasks as complete/incomplete
- Delete tasks

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation

1. Clone or download the repository
2. Install dependencies (if using UV):
   ```bash
   uv sync
   ```

   Or install directly with pip if all dependencies are standard library:
   ```bash
   pip install -e .
   ```

## Usage

### Add a Task
```bash
python -m src.todo_app.main add "Task Title" "Optional Description"
```

### View All Tasks
```bash
python -m src.todo_app.main list
```

### Update a Task
```bash
python -m src.todo_app.main update 1 "New Title" "New Description"
```

### Mark Task as Complete
```bash
python -m src.todo_app.main complete 1
```

### Mark Task as Incomplete
```bash
python -m src.todo_app.main incomplete 1
```

### Delete a Task
```bash
python -m src.todo_app.main delete 1
```

### Get Help
```bash
python -m src.todo_app.main --help
python -m src.todo_app.main add --help
python -m src.todo_app.main list --help
```

## Example Workflow

```bash
# Add tasks
python -m src.todo_app.main add "Complete project" "Finish the documentation"
python -m src.todo_app.main add "Buy groceries" "Milk and bread"

# View all tasks
python -m src.todo_app.main list

# Mark first task as complete
python -m src.todo_app.main complete 1

# Update the second task
python -m src.todo_app.main update 2 "Buy groceries" "Milk, bread, eggs"

# View all tasks again to see changes
python -m src.todo_app.main list

# Delete a task
python -m src.todo_app.main delete 2
```

## Architecture

The application follows a clean architecture pattern:

- **Models**: Task model with validation
- **Services**: TodoService for business logic and in-memory storage
- **CLI**: Command-line interface with argument parsing and command handling

## Testing

To run the tests:

```bash
pytest tests/
```

The application includes unit tests for models and services, as well as integration tests for the CLI commands.