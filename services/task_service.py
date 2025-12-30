"""Task service for in-memory CRUD operations."""

from typing import Optional

from todo_app.models.task import Task


class TaskService:
    """Service for managing tasks in memory.

    Provides CRUD operations for tasks with sequential ID generation.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects.
        _next_id: Next available sequential ID for new tasks.
    """

    def __init__(self) -> None:
        """Initialize the task service with empty storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and store a new task.

        Args:
            title: Task title (1-256 characters, required).
            description: Optional task description (0-500 characters).

        Returns:
            The newly created Task with assigned ID.
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks sorted by ID.

        Returns:
            List of all tasks sorted in ascending order by ID.
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update_task(self, task_id: int, new_title: str) -> Task:
        """Update a task's title.

        Args:
            task_id: The ID of the task to update.
            new_title: New title for the task.

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id does not exist.
            ValueError: If new_title is invalid.
        """
        task = self._tasks[task_id]
        task.update_title(new_title)
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if task was deleted, False if not found.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id does not exist.
        """
        task = self._tasks[task_id]
        task.mark_complete()
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id does not exist.
        """
        task = self._tasks[task_id]
        task.mark_incomplete()
        return task

    @property
    def task_count(self) -> int:
        """Return the number of tasks in storage."""
        return len(self._tasks)
