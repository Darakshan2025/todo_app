"""Main menu controller for the todo application."""

from todo_app.cli.handlers import CLIHandler
from todo_app.services.task_service import TaskService


class MenuController:
    """Controller for the main menu and user interactions.

    Coordinates between the CLI handler and task service
    to provide the complete todo application experience.
    """

    def __init__(self, service: TaskService, handler: CLIHandler) -> None:
        """Initialize the menu controller.

        Args:
            service: The TaskService for task operations.
            handler: The CLIHandler for input/output.
        """
        self._service = service
        self._handler = handler

    def run(self) -> None:
        """Run the main menu loop.

        Continuously displays the menu and processes user choices
        until the user selects Exit.
        """
        try:
            while True:
                self._handler.display_menu()
                choice = self._handler.get_menu_choice()
                self.handle_choice(choice)
        except KeyboardInterrupt:
            self._handler.display_goodbye()

    def handle_choice(self, choice: int) -> None:
        """Handle a menu choice.

        Args:
            choice: The menu choice number (1-7).
        """
        if choice == 1:
            self.handle_add_task()
        elif choice == 2:
            self.handle_view_tasks()
        elif choice == 3:
            self.handle_update_task()
        elif choice == 4:
            self.handle_delete_task()
        elif choice == 5:
            self.handle_mark_complete()
        elif choice == 6:
            self.handle_mark_incomplete()
        elif choice == 7:
            self.handle_exit()

    def handle_add_task(self) -> None:
        """Handle the Add Task menu option."""
        title = self._handler.get_task_title()
        description = self._handler.get_task_description()

        task = self._service.add_task(title, description)
        self._handler.display_success(f"Task added successfully! (ID: {task.id})")

    def handle_view_tasks(self) -> None:
        """Handle the View Tasks menu option."""
        tasks = self._service.get_all_tasks()

        if not tasks:
            self._handler.display_empty_list()
        else:
            self._handler.display_tasks(tasks)

    def handle_update_task(self) -> None:
        """Handle the Update Task menu option."""
        task_id = self._handler.get_task_id("Enter task ID to update: ")

        task = self._service.get_task(task_id)
        if task is None:
            self._handler.display_task_not_found(task_id)
            return

        new_title = self._handler.get_task_title("Enter new title: ")
        self._service.update_task(task_id, new_title)
        self._handler.display_success("Task updated successfully!")

    def handle_delete_task(self) -> None:
        """Handle the Delete Task menu option."""
        task_id = self._handler.get_task_id("Enter task ID to delete: ")

        task = self._service.get_task(task_id)
        if task is None:
            self._handler.display_task_not_found(task_id)
            return

        self._service.delete_task(task_id)
        self._handler.display_success("Task deleted successfully!")

    def handle_mark_complete(self) -> None:
        """Handle the Mark Task Complete menu option."""
        task_id = self._handler.get_task_id("Enter task ID: ")

        task = self._service.get_task(task_id)
        if task is None:
            self._handler.display_task_not_found(task_id)
            return

        if task.is_complete:
            self._handler.display_already_complete(task_id)
            return

        self._service.mark_complete(task_id)
        self._handler.display_success("Task marked as complete!")

    def handle_mark_incomplete(self) -> None:
        """Handle the Mark Task Incomplete menu option."""
        task_id = self._handler.get_task_id("Enter task ID: ")

        task = self._service.get_task(task_id)
        if task is None:
            self._handler.display_task_not_found(task_id)
            return

        if not task.is_complete:
            self._handler.display_already_incomplete(task_id)
            return

        self._service.mark_incomplete(task_id)
        self._handler.display_success("Task marked as incomplete!")

    def handle_exit(self) -> None:
        """Handle the Exit menu option."""
        self._handler.display_goodbye()
