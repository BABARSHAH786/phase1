# Todo Console App

A simple console-based todo application that allows users to manage their tasks with basic CRUD operations.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with status indicators
- Update existing tasks
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Prerequisites

- Python 3.13 or higher

## Usage

To run the application, execute the following command from the project root:

```bash
python src/main.py
```

Follow the on-screen menu prompts to manage your tasks.

## Architecture

The application follows a layered architecture:

- **UI Layer** (`src/main.py`): Handles user interaction and menu display
- **Business Logic** (`src/task_manager.py`): Implements core task operations
- **Data Model** (`src/models.py`): Defines the Task structure
- **Utilities** (`src/utils.py`): Contains validation and helper functions

## File Structure

```
src/
├── main.py          # Main application loop and UI handlers
├── task_manager.py  # Business logic for task operations
├── models.py        # Task data model definition
└── utils.py         # Validation and utility functions
```"# phase1" 
