# Console Todo Application

A simple, in-memory console-based todo application built with Python.

## Features

- Add, view, update, delete, and mark tasks as complete
- Clean console interface
- In-memory storage (no persistence)
- Simple command-line interface

## Prerequisites

- Python 3.13+
- UV package manager (optional, for dependency management)

## Setup

1. Clone the repository
2. Install dependencies: `uv sync` (or `pip install -r requirements.txt` if using pip)
3. Run the application: `python src/main.py`

## Usage

Once the application is running, you can use the following commands:

- `add <task description>` - Add a new todo task
- `view` - View all current tasks
- `update <id> <new description>` - Update a task's description
- `delete <id>` - Delete a task
- `complete <id>` - Mark a task as complete
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Example Session
```
> add Buy groceries
Task added: "Buy groceries" (ID: 1)

> add Complete project
Task added: "Complete project" (ID: 2)

> view
1. [ ] Buy groceries
2. [ ] Complete project

> complete 1
Task 1 marked as complete

> view
1. [x] Buy groceries
2. [ ] Complete project

> update 2 Complete project by Friday
Task 2 updated to: "Complete project by Friday"

> view
1. [x] Buy groceries
2. [ ] Complete project by Friday

> quit
```