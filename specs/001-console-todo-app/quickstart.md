# Quickstart Guide: Console Todo App

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup
1. Clone or create the project directory
2. Install dependencies using UV:
   ```bash
   uv sync
   ```
3. Or run directly with Python if all dependencies are standard library:
   ```bash
   python src/todo_app/main.py --help
   ```

## Basic Usage

### Add a Task
```bash
python src/todo_app/main.py add "Buy groceries" "Milk, bread, eggs"
```

### View All Tasks
```bash
python src/todo_app/main.py list
```

### Update a Task
```bash
python src/todo_app/main.py update 1 "Buy groceries" "Milk, bread, eggs, fruits"
```

### Mark Task as Complete
```bash
python src/todo_app/main.py complete 1
```

### Mark Task as Incomplete
```bash
python src/todo_app/main.py incomplete 1
```

### Delete a Task
```bash
python src/todo_app/main.py delete 1
```

## Example Workflow
```bash
# Add tasks
python src/todo_app/main.py add "Complete project" "Finish the documentation"
python src/todo_app/main.py add "Buy groceries" "Milk and bread"

# View all tasks
python src/todo_app/main.py list

# Mark first task as complete
python src/todo_app/main.py complete 1

# Update the second task
python src/todo_app/main.py update 2 "Buy groceries" "Milk, bread, eggs, fruits"

# View all tasks again to see changes
python src/todo_app/main.py list
```

## Troubleshooting
- If you get a "command not found" error, ensure you're running from the project root
- If you encounter issues with arguments containing spaces, ensure they're properly quoted
- For help with any command: `python src/todo_app/main.py --help`