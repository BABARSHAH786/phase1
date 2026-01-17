<!-- ---
id: 2
title: Create Tasks
stage: tasks
date: 2025-01-10
surface: agent
model: Qwen
feature: task-crud
branch: 1-task-crud
user: user
command: "/sp.tasks"
labels: ["tasks", "todo-app", "implementation"]
links:
  spec: "specs/features/task-crud.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/features/tasks.md"
tests:
  - "Manual validation of task completeness"
--- -->

## Prompt

Create a detailed task breakdown for implementing the Todo Console App. Reference:
- @AGENTS.md
- @specs/features/task-crud.md
- @specs/architecture.md

## Task Requirements

Create specs/tasks.md with atomic work units. Each task needs:
- Task ID (T-001, T-002, etc.)
- Title
- Description
- Implementation steps
- Files to create/modify
- Acceptance criteria checklist
- Dependencies

### Task List

**T-001: Setup Project Structure**
- Create directories: src/, specs/, specs/features/
- Create empty __init__.py
- Create README.md
- Setup .gitignore
Dependencies: None

**T-002: Create Task Model**
- Create src/models.py
- Define Task dataclass
- Add all 6 fields with types
- Add to_display_string() method
Dependencies: T-001

**T-003: Create Validation Utils**
- Create src/utils.py
- Implement validate_title()
- Implement validate_description()
- Implement format_task_display()
- Implement get_status_icon()
- Implement confirm_action()
Dependencies: T-002

**T-004: Create Task Manager**
- Create src/task_manager.py
- Initialize _tasks list and _next_id
- Implement create_task()
- Implement get_all_tasks()
- Implement get_task_by_id()
- Implement update_task()
- Implement delete_task()
- Implement toggle_task_status()
Dependencies: T-002, T-003

**T-005: Create UI - Menu & Loop**
- Create src/main.py
- Implement display_menu()
- Implement get_user_choice()
- Implement main() with loop
Dependencies: T-004

**T-006: Create UI - Add Task Handler**
- Implement handle_add_task() in main.py
- Prompt for title
- Prompt for description
- Call create_task()
- Display confirmation
Dependencies: T-005

**T-007: Create UI - View Tasks Handler**
- Implement handle_view_tasks() in main.py
- Get all tasks
- Display empty message if needed
- Format and display each task
Dependencies: T-005

**T-008: Create UI - Update Task Handler**
- Implement handle_update_task() in main.py
- Prompt for ID
- Check task exists
- Prompt for new title/description
- Call update_task()
- Display confirmation
Dependencies: T-005

**T-009: Create UI - Delete Task Handler**
- Implement handle_delete_task() in main.py
- Prompt for ID
- Check task exists
- Confirm deletion
- Call delete_task()
- Display confirmation
Dependencies: T-005

**T-010: Create UI - Mark Complete Handler**
- Implement handle_mark_complete() in main.py
- Prompt for ID
- Check task exists
- Call toggle_task_status()
- Display confirmation
Dependencies: T-005

**T-011: Add Error Handling**
- Add try-except to all handlers
- Display user-friendly error messages
- Allow retry without crash
Dependencies: T-006 through T-010

**T-012: Manual Testing**
- Test all 5 features
- Test valid inputs
- Test invalid inputs
- Test edge cases
- Fix any bugs found
Dependencies: T-011

Format as checklist-style Markdown with clear task dependencies.

## Response snapshot

I have created the tasks.md file for implementing the Todo Console App with all the required components. The file includes:

1. A clear feature overview
2. Implementation strategy with phased approach
3. Dependencies and parallel execution opportunities
4. Detailed task breakdown organized by phases:
   - Phase 1: Setup
   - Phase 2: Foundational Components
   - Phase 3-7: User Stories in priority order (P1-P5)
   - Phase 8: Error Handling & Validation
   - Phase 9: Polish & Integration

Each task follows the required checklist format with proper IDs, story labels where applicable, and clear descriptions. The tasks are organized by user story to enable independent implementation and testing, which aligns with the specification requirements.

## Outcome

- ✅ Impact: Created comprehensive task breakdown for Todo Console App implementation
- 🧪 Tests: Manual validation of task completeness and formatting
- 📁 Files: specs/features/tasks.md created with proper structure
- 🔁 Next prompts: Ready for implementation phase
- 🧠 Reflection: The task breakdown follows the phased approach based on user story priorities, ensuring an independently testable MVP can be delivered quickly.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation with Phase 1 tasks