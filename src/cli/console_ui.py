"""
Console UI for the todo application.
"""
from typing import Optional
from src.services.todo_service import TodoService


class ConsoleUI:
    """
    Console user interface for the todo application.
    """
    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service

    def display_tasks(self):
        """
        Display all tasks in a formatted way.
        """
        tasks = self.todo_service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "✓" if task.completed else " "
            print(f"{task.id}. [{status}] {task.title}")

    def handle_add(self, title: str) -> bool:
        """
        Handle the add command.

        Args:
            title: The title of the task to add

        Returns:
            True if successful, False otherwise
        """
        try:
            task = self.todo_service.add_task(title)
            print(f"Task added: \"{task.title}\" (ID: {task.id})")
            return True
        except ValueError as e:
            print(f"Error: {e}")
            return False

    def handle_view(self):
        """
        Handle the view command.
        """
        self.display_tasks()

    def handle_complete(self, task_id_str: str) -> bool:
        """
        Handle the complete command.

        Args:
            task_id_str: String representation of the task ID

        Returns:
            True if successful, False otherwise
        """
        try:
            task_id = int(task_id_str)
            success = self.todo_service.mark_task_complete(task_id)
            if success:
                print(f"Task {task_id} marked as complete")
                return True
            else:
                print(f"Task with ID {task_id} not found")
                return False
        except ValueError:
            print("Error: Task ID must be a number")
            return False

    def handle_update(self, task_id_str: str, new_title: str) -> bool:
        """
        Handle the update command.

        Args:
            task_id_str: String representation of the task ID
            new_title: The new title for the task

        Returns:
            True if successful, False otherwise
        """
        try:
            task_id = int(task_id_str)
            success = self.todo_service.update_task(task_id, new_title)
            if success:
                print(f"Task {task_id} updated to: \"{new_title}\"")
                return True
            else:
                print(f"Task with ID {task_id} not found")
                return False
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Error: Task ID must be a number")
            else:
                print(f"Error: {e}")
            return False

    def handle_delete(self, task_id_str: str) -> bool:
        """
        Handle the delete command.

        Args:
            task_id_str: String representation of the task ID

        Returns:
            True if successful, False otherwise
        """
        try:
            task_id = int(task_id_str)
            success = self.todo_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted")
                return True
            else:
                print(f"Task with ID {task_id} not found")
                return False
        except ValueError:
            print("Error: Task ID must be a number")
            return False

    def show_help(self):
        """
        Show help information with available commands.
        """
        print("Available commands:")
        print("  add <task description>    - Add a new todo task")
        print("  view                      - View all current tasks")
        print("  update <id> <new desc>    - Update a task's description")
        print("  delete <id>               - Delete a task")
        print("  complete <id>             - Mark a task as complete")
        print("  help                      - Show this help message")
        print("  quit or exit              - Exit the application")

    def handle_command(self, command: str) -> Optional[bool]:
        """
        Handle a command string and execute the appropriate action.

        Args:
            command: The command string to process

        Returns:
            True if the command indicates the app should quit,
            False if there was an error, None if normal execution
        """
        if not command.strip():
            return None

        parts = command.strip().split(' ', 1)
        cmd = parts[0].lower()

        if cmd == 'quit' or cmd == 'exit':
            return True
        elif cmd == 'help':
            self.show_help()
            return None
        elif cmd == 'add':
            if len(parts) < 2:
                print("Error: Please provide a task description")
                return None
            self.handle_add(parts[1])
            return None
        elif cmd == 'view':
            self.handle_view()
            return None
        elif cmd == 'complete':
            if len(parts) < 2:
                print("Error: Please provide a task ID")
                return None
            self.handle_complete(parts[1])
            return None
        elif cmd == 'update':
            if len(parts) < 2:
                print("Error: Please provide a task ID and new description")
                return None
            # Split the remainder by first space to separate ID from new title
            remainder = parts[1]
            id_and_title = remainder.split(' ', 1)
            if len(id_and_title) < 2:
                print("Error: Please provide both a task ID and new description")
                return None
            self.handle_update(id_and_title[0], id_and_title[1])
            return None
        elif cmd == 'delete':
            if len(parts) < 2:
                print("Error: Please provide a task ID")
                return None
            self.handle_delete(parts[1])
            return None
        else:
            print(f"Unknown command: {cmd}")
            print("Type 'help' for available commands")
            return None