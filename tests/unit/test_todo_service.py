"""
Unit tests for the TodoService class.
"""
import pytest
from src.services.todo_service import TodoService
from src.models.todo_model import TodoTask


class TestTodoService:
    """
    Unit tests for TodoService functionality.
    """
    def test_add_task_success(self):
        """
        Test that adding a task works correctly.
        """
        service = TodoService()
        task = service.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.completed is False
        assert len(service.get_all_tasks()) == 1

    def test_add_task_auto_increment_id(self):
        """
        Test that task IDs are auto-incremented.
        """
        service = TodoService()
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")

        assert task1.id == 1
        assert task2.id == 2

    def test_add_task_empty_title_fails(self):
        """
        Test that adding a task with empty title raises ValueError.
        """
        service = TodoService()

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            service.add_task("")

    def test_add_task_whitespace_only_title_fails(self):
        """
        Test that adding a task with whitespace-only title raises ValueError.
        """
        service = TodoService()

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            service.add_task("   ")

    def test_get_all_tasks_initially_empty(self):
        """
        Test that initially there are no tasks.
        """
        service = TodoService()
        tasks = service.get_all_tasks()

        assert len(tasks) == 0

    def test_get_all_tasks_returns_copy(self):
        """
        Test that get_all_tasks returns a copy of the internal list.
        """
        service = TodoService()
        service.add_task("Test task")

        tasks = service.get_all_tasks()
        tasks.clear()  # Modify the returned list

        # Original list should not be affected
        original_tasks = service.get_all_tasks()
        assert len(original_tasks) == 1

    def test_get_all_tasks_returns_all_tasks(self):
        """
        Test that get_all_tasks returns all tasks in the correct order.
        """
        service = TodoService()
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3
        assert tasks[0].title == "First task"
        assert tasks[1].title == "Second task"
        assert tasks[2].title == "Third task"

    def test_get_task_by_id_found(self):
        """
        Test that getting a task by ID works when the task exists.
        """
        service = TodoService()
        original_task = service.add_task("Test task")

        found_task = service.get_task_by_id(1)

        assert found_task is not None
        assert found_task.id == original_task.id
        assert found_task.title == original_task.title
        assert found_task.completed == original_task.completed

    def test_get_task_by_id_not_found(self):
        """
        Test that getting a task by ID returns None when the task doesn't exist.
        """
        service = TodoService()
        service.add_task("Test task")

        found_task = service.get_task_by_id(999)

        assert found_task is None

    def test_mark_task_complete_success(self):
        """
        Test that marking a task as complete works.
        """
        service = TodoService()
        task = service.add_task("Test task")

        success = service.mark_task_complete(1)

        assert success is True
        assert task.completed is True

    def test_mark_task_complete_not_found(self):
        """
        Test that marking a non-existent task as complete returns False.
        """
        service = TodoService()
        service.add_task("Test task")

        success = service.mark_task_complete(999)

        assert success is False

    def test_update_task_success(self):
        """
        Test that updating a task works.
        """
        service = TodoService()
        task = service.add_task("Original task")

        success = service.update_task(1, "Updated task")

        assert success is True
        assert task.title == "Updated task"

    def test_update_task_empty_title_fails(self):
        """
        Test that updating a task with empty title raises ValueError.
        """
        service = TodoService()
        service.add_task("Original task")

        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            service.update_task(1, "")

    def test_update_task_not_found(self):
        """
        Test that updating a non-existent task returns False.
        """
        service = TodoService()
        service.add_task("Original task")

        success = service.update_task(999, "New title")

        assert success is False

    def test_delete_task_success(self):
        """
        Test that deleting a task works.
        """
        service = TodoService()
        service.add_task("Test task")

        success = service.delete_task(1)

        assert success is True
        assert len(service.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """
        Test that deleting a non-existent task returns False.
        """
        service = TodoService()
        service.add_task("Test task")

        success = service.delete_task(999)

        assert success is False