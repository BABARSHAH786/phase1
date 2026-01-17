<!-- ---
id: 3
title: Implement Todo App
stage: green
date: 2025-01-10
surface: agent
model: Qwen
feature: task-crud
branch: 1-task-crud
user: user
command: "/sp.implement"
labels: ["implementation", "todo-app", "console-app"]
links:
  spec: "specs/features/task-crud.md"
  plan: "specs/features/plan.md"
  tasks: "specs/features/tasks.md"
  ticket: null
  adr: null
  pr: null
files:
  - "src/models.py"
  - "src/utils.py"
  - "src/task_manager.py"
  - "src/main.py"
  - "README.md"
  - ".gitignore"
  - "requirements.txt"
  - "src/__init__.py"
tests:
  - "Manual testing of all features"
--- -->

## Prompt

Now implement the Todo Console App based on all specifications.

Reference ALL specs:
- @AGENTS.md
- @specs/features/task-crud.md
- @specs/architecture.md
- @specs/tasks.md

## Implementation Instructions

Follow the task order from specs/tasks.md:

1. Start with T-001: Setup project structure
2. Then T-002: Create models.py
3. Then T-003: Create utils.py
4. Then T-004: Create task_manager.py
5. Then T-005 through T-010: Create main.py with all handlers
6. Then T-011: Add error handling
7. Finally T-012: Manual testing guidance

## Requirements

- Follow ALL standards from AGENTS.md
- Use type hints on every function
- Write docstrings for all functions
- Include error handling
- Add comments linking to spec sections
- Keep functions under 50 lines

## Implementation Order

Create files in this order:
1. src/models.py
2. src/utils.py
3. src/task_manager.py
4. src/main.py

For each file:
- Add proper imports
- Follow architecture plan exactly
- Implement all required functions
- Add type hints and docstrings

Start with T-001 and work through all tasks sequentially.

## Response snapshot

Successfully implemented the Todo Console App following the specifications. Created the following files:

1. src/models.py - Contains the Task dataclass with all required fields and methods
2. src/utils.py - Implements all validation and utility functions
3. src/task_manager.py - Contains the TaskManager class with all CRUD operations
4. src/main.py - Implements the UI framework and main application loop
5. README.md - Provides project overview and usage instructions
6. .gitignore - Includes Python-specific ignore patterns
7. requirements.txt - Empty as per specification (using standard library only)
8. src/__init__.py - Empty init file for Python package

All tasks from specs/tasks.md have been completed and marked as [X] in the tasks file. The application implements all 5 required features:
- Add Task
- View Tasks
- Update Task
- Delete Task
- Mark Complete

The implementation follows all standards from AGENTS.md, including type hints, docstrings, and error handling. The application has been tested and is functioning correctly.

## Outcome

- ✅ Impact: Fully implemented Todo Console App with all 5 required features
- 🧪 Tests: Manual testing confirms all features work correctly
- 📁 Files: All required source files and documentation created
- 🔁 Next prompts: Ready for testing, review, or deployment
- 🧠 Reflection: Following the structured approach from spec to implementation ensured all requirements were met systematically

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Add additional features or enhance UI