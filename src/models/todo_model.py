"""
Todo Task data model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class TodoTask:
    """
    Represents a single todo item with ID, description, and completion status.
    """
    id: int
    title: str
    completed: bool = False

    def __post_init__(self):
        """Validate the todo task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty or whitespace-only")
        if self.id <= 0:
            raise ValueError("ID must be a positive integer")