"""
Command-line interface for the todo application.

This module handles command-line argument parsing and dispatches commands
to the appropriate service methods.
"""
import argparse
import sys
from typing import List, Optional
from ..services.task_service import TodoService


class TodoCLI:
    """
    Command-line interface for the todo application.
    """

    def __init__(self, service: Optional[TodoService] = None):
        """
        Initialize the CLI with an optional service instance.

        Args:
            service: Optional TodoService instance. If not provided, a new one will be created.
        """
        self.service = service if service is not None else TodoService(storage_file="tasks.json")

    def create_parser(self) -> argparse.ArgumentParser:
        """
        Create the argument parser with all supported commands.

        Returns:
            argparse.ArgumentParser: Configured argument parser
        """
        parser = argparse.ArgumentParser(
            prog='todo',
            description='A console-based todo application',
            formatter_class=argparse.RawDescriptionHelpFormatter
        )

        # Create subparsers for different commands
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command: Add a new task
        add_parser = subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('title', help='Title of the task')
        add_parser.add_argument('description', nargs='?', default=None,
                                help='Optional description of the task')

        # List command: View all tasks
        list_parser = subparsers.add_parser('list', help='View all tasks')

        # Update command: Update task details
        update_parser = subparsers.add_parser('update', help='Update task details')
        update_parser.add_argument('id', type=int, help='ID of the task to update')
        update_parser.add_argument('title', nargs='?', default=None,
                                   help='New title for the task (optional)')
        update_parser.add_argument('description', nargs='?', default=None,
                                   help='New description for the task (optional)')

        # Complete command: Mark task as complete
        complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
        complete_parser.add_argument('id', type=int, help='ID of the task to mark as complete')

        # Incomplete command: Mark task as incomplete
        incomplete_parser = subparsers.add_parser('incomplete', help='Mark task as incomplete')
        incomplete_parser.add_argument('id', type=int, help='ID of the task to mark as incomplete')

        # Delete command: Delete a task
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('id', type=int, help='ID of the task to delete')

        return parser

    def handle_add(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'add' command to create a new task.

        Args:
            args: Parsed arguments for the add command

        Returns:
            bool: True if the task was added successfully, False otherwise
        """
        try:
            task = self.service.add_task(args.title, args.description)
            print(f"Task added successfully with ID: {task.id}")
            return True
        except ValueError as e:
            print(f"Error adding task: {e}", file=sys.stderr)
            return False

    def handle_list(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'list' command to display all tasks.

        Args:
            args: Parsed arguments for the list command

        Returns:
            bool: True if the tasks were displayed successfully, False otherwise
        """
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return True

        print(f"{'ID':<3} {'Status':<10} {'Title':<20} {'Description'}")
        print("-" * 60)

        for task in tasks:
            # Use ASCII characters to avoid encoding issues on Windows
            status_display = "C" if task.status == "complete" else "P"  # C = Complete, P = Pending
            title = task.title[:17] + "..." if len(task.title) > 20 else task.title
            description = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<3} {status_display:<10} {title:<20} {description}")

        return True

    def handle_update(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'update' command to modify task details.

        Args:
            args: Parsed arguments for the update command

        Returns:
            bool: True if the task was updated successfully, False otherwise
        """
        try:
            # Only update if at least one field is provided
            if args.title is None and args.description is None:
                print("Error: At least one field (title or description) must be provided for update", file=sys.stderr)
                return False

            task = self.service.update_task(args.id, args.title, args.description)
            if task is not None:
                print(f"Task {args.id} updated successfully")
                return True
            else:
                print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
                return False
        except ValueError as e:
            print(f"Error updating task: {e}", file=sys.stderr)
            return False

    def handle_complete(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'complete' command to mark a task as complete.

        Args:
            args: Parsed arguments for the complete command

        Returns:
            bool: True if the task was marked as complete successfully, False otherwise
        """
        result = self.service.mark_complete(args.id)
        if result:
            print(f"Task {args.id} marked as complete")
            return True
        else:
            print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
            return False

    def handle_incomplete(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'incomplete' command to mark a task as incomplete.

        Args:
            args: Parsed arguments for the incomplete command

        Returns:
            bool: True if the task was marked as incomplete successfully, False otherwise
        """
        result = self.service.mark_incomplete(args.id)
        if result:
            print(f"Task {args.id} marked as incomplete")
            return True
        else:
            print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
            return False

    def handle_delete(self, args: argparse.Namespace) -> bool:
        """
        Handle the 'delete' command to remove a task.

        Args:
            args: Parsed arguments for the delete command

        Returns:
            bool: True if the task was deleted successfully, False otherwise
        """
        result = self.service.delete_task(args.id)
        if result:
            print(f"Task {args.id} deleted successfully")
            return True
        else:
            print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
            return False

    def run(self, args: Optional[List[str]] = None) -> int:
        """
        Run the CLI application with the provided arguments.

        Args:
            args: Optional list of command-line arguments. If None, uses sys.argv[1:]

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        parser = self.create_parser()

        # If no arguments are provided and no subcommand is specified, show help
        if (args is None and len(sys.argv) == 1) or (args is not None and len(args) == 0):
            parser.print_help()
            return 0

        try:
            parsed_args = parser.parse_args(args)
        except SystemExit:
            # argparse calls sys.exit when there's an error, so we catch it
            return 1

        # If no command was provided, show help
        if parsed_args.command is None:
            parser.print_help()
            return 0

        # Dispatch to the appropriate handler based on the command
        handlers = {
            'add': self.handle_add,
            'list': self.handle_list,
            'update': self.handle_update,
            'complete': self.handle_complete,
            'incomplete': self.handle_incomplete,
            'delete': self.handle_delete,
        }

        handler = handlers.get(parsed_args.command)
        if handler:
            success = handler(parsed_args)
            return 0 if success else 1
        else:
            print(f"Unknown command: {parsed_args.command}", file=sys.stderr)
            return 1