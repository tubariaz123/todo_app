"""
Main entry point for the todo application.
"""
from .cli.cli import TodoCLI
import sys


def main():
    """
    Main function that runs the todo application.
    """
    cli = TodoCLI()
    exit_code = cli.run()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()