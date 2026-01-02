"""
Main entry point for the console todo application.
"""
from src.services.todo_service import TodoService
from src.cli.console_ui import ConsoleUI


def main():
    """
    Main function to run the console todo application.
    """
    print("Welcome to the Console Todo Application!")
    print("Type 'help' for available commands or 'quit' to exit.")
    print()

    # Initialize the todo service and console UI
    todo_service = TodoService()
    console_ui = ConsoleUI(todo_service)

    # Main command loop
    while True:
        try:
            command = input("> ").strip()
            result = console_ui.handle_command(command)

            # If result is True, user wants to quit
            if result is True:
                print("Goodbye!")
                break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()