"""CLI input/output handlers."""

from typing import Optional

from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


class CLIHandler:
    """Handles CLI input and output for the todo application.

    Provides display methods for showing information to users
    and input methods for getting validated user input.
    """

    def __init__(self, service: TaskService) -> None:
        """Initialize the CLI handler with a task service.

        Args:
            service: The TaskService instance for task operations.
        """
        self._service = service

    # ========== DISPLAY METHODS ==========

    def display_menu(self) -> None:
        """Display the main menu."""
        print()
        print("=== Todo Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print()

    def display_tasks(self, tasks: list[Task]) -> None:
        """Display a list of tasks.

        Args:
            tasks: List of Task objects to display.
        """
        print("=== Your Tasks ===")
        print(f"{'Status':<8} | {'Title':<18} | {'Created'}")
        print("----------+------------------+------------")

        for task in tasks:
            status = f"[{task.id}✓]" if task.is_complete else f"[{task.id} ]"
            title = task.title[:18] + "..." if len(task.title) > 18 else task.title
            created = task.created_at.strftime("%Y-%m-%d %H:%M")
            print(f"{status:<8} | {title:<18} | {created}")

        print()
        print(f"{len(tasks)} task(s) displayed")

    def display_empty_list(self) -> None:
        """Display message for empty task list."""
        print("No tasks yet. Add a task to get started!")

    def display_success(self, message: str) -> None:
        """Display a success message.

        Args:
            message: The success message to display.
        """
        print(message)

    def display_error(self, message: str) -> None:
        """Display an error message.

        Args:
            message: The error message to display.
        """
        print(message)

    def display_goodbye(self) -> None:
        """Display goodbye message."""
        print("Goodbye!")

    def display_invalid_choice(self) -> None:
        """Display message for invalid menu choice."""
        print("Invalid choice. Please enter a number between 1 and 7.")

    def display_task_not_found(self, task_id: int) -> None:
        """Display message when task ID is not found.

        Args:
            task_id: The task ID that was not found.
        """
        print(f"Task ID {task_id} not found. Please try again:")

    def display_already_complete(self, task_id: int) -> None:
        """Display message when task is already complete.

        Args:
            task_id: The task ID that is already complete.
        """
        print(f"Task {task_id} is already complete.")

    def display_already_incomplete(self, task_id: int) -> None:
        """Display message when task is already incomplete.

        Args:
            task_id: The task ID that is already incomplete.
        """
        print(f"Task {task_id} is already incomplete.")

    # ========== INPUT METHODS ==========

    def get_menu_choice(self) -> int:
        """Get and validate a menu choice from the user.

        Returns:
            The validated menu choice (1-7).

        Raises:
            KeyboardInterrupt: If user cancels with Ctrl+C.
        """
        while True:
            try:
                choice = input("Enter your choice (1-7): ").strip()
                if not choice:
                    continue

                number = int(choice)
                if 1 <= number <= 7:
                    return number
                else:
                    self.display_invalid_choice()
            except ValueError:
                self.display_invalid_choice()
            except KeyboardInterrupt:
                raise

    def get_task_id(self, prompt: str = "Enter task ID: ") -> int:
        """Get and validate a task ID from the user.

        Args:
            prompt: The input prompt to display.

        Returns:
            The validated task ID as an integer.

        Raises:
            KeyboardInterrupt: If user cancels with Ctrl+C.
        """
        while True:
            try:
                task_id_str = input(prompt).strip()
                if not task_id_str:
                    continue

                task_id = int(task_id_str)
                if task_id > 0:
                    return task_id
                else:
                    print("Please enter a valid task ID (positive number).")
            except ValueError:
                print("Please enter a valid number.")
            except KeyboardInterrupt:
                raise

    def get_task_title(self, prompt: str = "Enter task title: ") -> str:
        """Get and validate a task title from the user.

        Args:
            prompt: The input prompt to display.

        Returns:
            The validated task title.

        Raises:
            KeyboardInterrupt: If user cancels with Ctrl+C.
        """
        while True:
            try:
                title = input(prompt).strip()

                if not title:
                    print("Task title cannot be empty. Please try again:")
                    continue

                if len(title) > 256:
                    print("Task title cannot exceed 256 characters. Please try again:")
                    continue

                return title
            except KeyboardInterrupt:
                raise

    def get_task_description(self, prompt: str = "Enter description (optional): ") -> str:
        """Get an optional task description from the user.

        Args:
            prompt: The input prompt to display.

        Returns:
            The description string (empty if user presses Enter).
        """
        try:
            description = input(prompt).strip()
            return description
        except KeyboardInterrupt:
            raise
