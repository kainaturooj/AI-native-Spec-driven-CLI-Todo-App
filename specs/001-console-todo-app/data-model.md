# Data Model: Console Todo Application

## Todo Task Entity

### Fields
- **id**: Integer (auto-incremented unique identifier)
- **title**: String (task description, non-empty)
- **completed**: Boolean (status indicator, default: False)

### Validation Rules
- Title must not be empty or whitespace-only
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- Default state: `completed = False`
- Transition to completed: via "complete" operation
- No transition back to incomplete (as not specified in requirements)

## Task Collection

### Structure
- In-memory list of Todo Task entities
- Maintained in the service layer
- No persistence outside application runtime

### Operations
- Add: Append new task to collection
- View: Return all tasks in collection
- Update: Modify existing task in collection
- Delete: Remove task from collection
- Complete: Update completion status in collection