"""
Todo service for managing todo tasks in memory.
"""
from typing import List, Optional
from src.models.todo_model import TodoTask


class TodoService:
    """
    Service class for managing todo tasks with in-memory storage.
    """
    def __init__(self):
        self._tasks: List[TodoTask] = []
        self._next_id = 1

    def add_task(self, title: str) -> TodoTask:
        """
        Add a new todo task with the given title.

        Args:
            title: The title/description of the task

        Returns:
            The newly created TodoTask with assigned ID
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or whitespace-only")

        task = TodoTask(id=self._next_id, title=title.strip(), completed=False)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Get all todo tasks.

        Returns:
            List of all TodoTask objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The TodoTask if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete by its ID.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def update_task(self, task_id: int, new_title: str) -> bool:
        """
        Update the title of a task by its ID.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task

        Returns:
            True if the task was found and updated, False otherwise
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title cannot be empty or whitespace-only")

        task = self.get_task_by_id(task_id)
        if task:
            task.title = new_title.strip()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False