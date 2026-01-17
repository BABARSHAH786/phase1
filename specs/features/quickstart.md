# Quickstart Guide: Todo Console App

## Getting Started

### Prerequisites
- Python 3.13 or higher
- Standard Python library (no external dependencies)

### Setup
1. Clone or download the project files
2. Ensure Python 3.13+ is installed and accessible from command line
3. Navigate to the project directory containing main.py

### Running the Application
```bash
python main.py
```

## Basic Usage

### Adding a Task
1. Select option "1. Add Task" from the main menu
2. Enter a title (1-200 characters)
3. Optionally enter a description (up to 1000 characters)
4. The system will confirm with the new task's ID

### Viewing All Tasks
1. Select option "2. View All Tasks" from the main menu
2. All tasks will be displayed with their ID, status, title, and creation time
3. Completed tasks show ✓, pending tasks show ⬜

### Updating a Task
1. Select option "3. Update Task" from the main menu
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)
5. The system will confirm the update

### Deleting a Task
1. Select option "4. Delete Task" from the main menu
2. Enter the task ID to delete
3. Confirm deletion with 'y' when prompted
4. The system will confirm the deletion

### Marking Task Complete/Incomplete
1. Select option "5. Mark Task as Complete/Incomplete" from the main menu
2. Enter the task ID to toggle
3. The system will confirm the new status

### Exiting the Application
1. Select option "6. Exit" from the main menu
2. The application will terminate gracefully

## Error Handling
- Invalid inputs will result in error messages without terminating the application
- Non-existent task IDs will show appropriate error messages
- Validation errors for titles/descriptions will guide users to correct input