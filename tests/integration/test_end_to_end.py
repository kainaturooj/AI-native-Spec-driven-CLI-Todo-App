"""
Integration tests for the todo application end-to-end functionality.
"""
import io
import sys
from contextlib import redirect_stdout
from src.services.todo_service import TodoService
from src.cli.console_ui import ConsoleUI


class TestEndToEnd:
    """
    Integration tests for end-to-end functionality.
    """
    def test_add_command_success(self):
        """
        Test that the add command works end-to-end.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_add("Buy groceries")

        output = f.getvalue().strip()

        assert "Task added: \"Buy groceries\" (ID: 1)" in output
        assert result is True
        assert len(service.get_all_tasks()) == 1
        assert service.get_all_tasks()[0].title == "Buy groceries"

    def test_add_command_empty_title_fails(self):
        """
        Test that the add command handles empty titles correctly.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_add("")

        output = f.getvalue().strip()

        assert "Error:" in output
        assert result is False
        assert len(service.get_all_tasks()) == 0

    def test_view_command_empty_list(self):
        """
        Test that the view command works with an empty list.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            ui.handle_view()

        output = f.getvalue().strip()

        assert "No tasks found." in output

    def test_view_command_with_tasks(self):
        """
        Test that the view command works with tasks.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Add a task first
        service.add_task("Buy groceries")
        service.add_task("Walk the dog")

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            ui.handle_view()

        output = f.getvalue().strip()

        assert "Buy groceries" in output
        assert "Walk the dog" in output
        assert "1." in output
        assert "2." in output
        assert "[ ]" in output  # Uncompleted tasks

    def test_complete_command_success(self):
        """
        Test that the complete command works end-to-end.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Add a task first
        service.add_task("Buy groceries")

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_complete("1")

        output = f.getvalue().strip()

        assert "Task 1 marked as complete" in output
        assert result is True

        # Check that the task is actually marked as complete
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].completed is True

    def test_complete_command_invalid_id(self):
        """
        Test that the complete command handles invalid IDs correctly.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_complete("999")

        output = f.getvalue().strip()

        assert "Task with ID 999 not found" in output
        assert result is False

    def test_update_command_success(self):
        """
        Test that the update command works end-to-end.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Add a task first
        service.add_task("Buy groceries")

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_update("1", "Buy food")

        output = f.getvalue().strip()

        assert "Task 1 updated to: \"Buy food\"" in output
        assert result is True

        # Check that the task is actually updated
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy food"

    def test_update_command_invalid_id(self):
        """
        Test that the update command handles invalid IDs correctly.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_update("999", "New title")

        output = f.getvalue().strip()

        assert "Task with ID 999 not found" in output
        assert result is False

    def test_delete_command_success(self):
        """
        Test that the delete command works end-to-end.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Add a task first
        service.add_task("Buy groceries")

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_delete("1")

        output = f.getvalue().strip()

        assert "Task 1 deleted" in output
        assert result is True
        assert len(service.get_all_tasks()) == 0

    def test_delete_command_invalid_id(self):
        """
        Test that the delete command handles invalid IDs correctly.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            result = ui.handle_delete("999")

        output = f.getvalue().strip()

        assert "Task with ID 999 not found" in output
        assert result is False

    def test_help_command(self):
        """
        Test that the help command displays information.
        """
        service = TodoService()
        ui = ConsoleUI(service)

        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            ui.show_help()

        output = f.getvalue()

        assert "Available commands:" in output
        assert "add" in output
        assert "view" in output
        assert "update" in output
        assert "delete" in output
        assert "complete" in output
        assert "help" in output
        assert "quit" in output