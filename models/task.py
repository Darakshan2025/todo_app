"""Task entity model."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier for the task (auto-generated).
        title: Short task description (1-256 characters, required).
        description: Detailed task notes (0-500 characters, optional).
        is_complete: Completion status (default: False).
        created_at: Timestamp when task was created.
        updated_at: Timestamp of last modification.
    """

    title: str
    id: int = 0
    description: str = ""
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate fields after initialization."""
        # Title validation
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if len(self.title) > 256:
            raise ValueError("Task title cannot exceed 256 characters")

        # Description validation (if provided)
        if self.description and len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")

    def mark_complete(self) -> None:
        """Mark task as complete and update timestamp."""
        self.is_complete = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete and update timestamp."""
        self.is_complete = False
        self.updated_at = datetime.now()

    def update_title(self, new_title: str) -> None:
        """Update task title and update timestamp.

        Args:
            new_title: New title for the task.

        Raises:
            ValueError: If title is empty or exceeds 256 characters.
        """
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")

        if len(new_title) > 256:
            raise ValueError("Task title cannot exceed 256 characters")

        self.title = new_title
        self.updated_at = datetime.now()
