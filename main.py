"""Main entry point for the Todo Application."""

from todo_app.services.task_service import TaskService
from todo_app.cli.handlers import CLIHandler
from todo_app.cli.menu import MenuController


def main() -> None:
    """Run the Todo Application.

    Initializes the service, handler, and menu controller,
    then starts the main menu loop.
    """
    # Initialize components
    service = TaskService()
    handler = CLIHandler(service)
    menu = MenuController(service, handler)

    # Run the application
    menu.run()


if __name__ == "__main__":
    main()
