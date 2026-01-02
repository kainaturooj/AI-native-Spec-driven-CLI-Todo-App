# CLI Contract: Console Todo Application

## Command Interface Specification

### Add Command
- **Syntax**: `add <task description>`
- **Input**: Task description string
- **Output**: Success message with assigned ID
- **Error Cases**: Empty description
- **Example**: `add Buy groceries` → "Task added: 'Buy groceries' (ID: 1)"

### View Command
- **Syntax**: `view`
- **Input**: None
- **Output**: List of all tasks with ID, status, and description
- **Error Cases**: None
- **Example**: `view` → List of all tasks or "No tasks found"

### Update Command
- **Syntax**: `update <id> <new description>`
- **Input**: Task ID (integer) and new description string
- **Output**: Success message
- **Error Cases**: Invalid ID, empty description
- **Example**: `update 1 Buy milk instead` → "Task 1 updated to: 'Buy milk instead'"

### Delete Command
- **Syntax**: `delete <id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**: Invalid ID
- **Example**: `delete 1` → "Task 1 deleted"

### Complete Command
- **Syntax**: `complete <id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**: Invalid ID
- **Example**: `complete 1` → "Task 1 marked as complete"

### Help Command
- **Syntax**: `help`
- **Input**: None
- **Output**: List of available commands
- **Error Cases**: None
- **Example**: `help` → List of commands with descriptions

### Quit/Exit Command
- **Syntax**: `quit` or `exit`
- **Input**: None
- **Output**: Exit message
- **Error Cases**: None
- **Example**: `quit` → Application exits

## Data Model Contract

### Todo Task
- **id**: Positive integer, unique within session
- **title**: Non-empty string
- **completed**: Boolean value (default: False)

## Error Handling Contract
- All error messages will be clear and informative
- Invalid commands will show appropriate error messages
- Non-existent task IDs will show "Task not found" message
- Empty descriptions will show "Description cannot be empty" message