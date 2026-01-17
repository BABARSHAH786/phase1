# Data Model: Task CRUD Operations

## Task Entity

### Fields
- **id** (int, required): Unique, auto-incremented identifier for each task
- **title** (str, required): Task title, 1-200 characters after trimming whitespace
- **description** (str | None, optional): Task description, max 1000 characters
- **completed** (bool, required): Boolean indicating completion status, default False
- **created_at** (datetime, required): Timestamp when task was created
- **updated_at** (datetime | None, optional): Timestamp when task was last updated, None initially

### Relationships
- No relationships to other entities in Phase I (standalone entity)

### Validation Rules
- Title: Required, 1-200 characters, whitespace trimmed
- Description: Optional, max 1000 characters, None if empty
- ID: Auto-generated, unique within the application session

### State Transitions
- **Status change**: `completed` field toggles between True (completed) and False (pending) via `toggle_task_status` operation

## TaskManager State

### Internal State
- **_tasks** (list[Task]): In-memory storage for all tasks in the system
- **_next_id** (int): Counter for generating unique IDs, starts at 1

### State Operations
- Add task: Append to `_tasks` list, increment `_next_id`
- Update task: Modify existing task in `_tasks` list
- Delete task: Remove from `_tasks` list
- Toggle status: Modify `completed` field of existing task in `_tasks` list