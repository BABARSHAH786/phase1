<!-- ---
id: 1
title: Specify Tasks
stage: spec
date: 2025-01-10
surface: agent
model: Qwen
feature: task-crud
branch: 1-task-crud
user: user
command: "/sp.specify"
labels: ["specification", "task-management", "crud"]
links:
  spec: "specs/features/task-crud.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/features/task-crud.md"
  - "specs/features/checklists/requirements.md"
tests:
  - "Manual validation of spec against requirements"
--- -->

## Prompt

Create a feature specification for the Todo Console App. Reference the constitution: @AGENTS.md

## Specification Requirements

Create specs/features/task-crud.md with:

### 1. Feature Overview
- Name: Task CRUD Operations
- Phase: I
- Scope: Console-based task management

### 2. User Stories
Write stories for 5 features:

**Add Task**
- I want to add a task with title
- I want to optionally add description
- I want to see confirmation

**View Tasks**
- I want to see all my tasks
- I want to see status (completed/pending)
- I want to see creation time

**Update Task**
- I want to update task title
- I want to update description
- I want to see confirmation

**Delete Task**
- I want to delete a task by ID
- I want confirmation prompt
- I want to see error if ID invalid

**Mark Complete**
- I want to toggle task status
- I want to see which status it changed to

### 3. Acceptance Criteria
For each feature, define:
- Input requirements
- Validation rules
- Success messages
- Error messages
- Display format

**Add Task Criteria:**
- Title: 1-200 chars, required, trimmed
- Description: optional, max 1000 chars
- Auto-generate unique ID
- Set completed = False
- Record created_at timestamp
- Show: "✓ Task added successfully! [ID: X]"

**View Tasks Criteria:**
- Empty list: "No tasks yet. Add one to get started!"
- Format: [ID] STATUS Title (Created: timestamp)
- STATUS: ✓ for completed, ⬜ for pending
- Show description below if present

**Update Task Criteria:**
- Prompt for ID
- Prompt for new title (Enter to skip)
- Prompt for new description (Enter to skip)
- At least one field must change
- Update updated_at timestamp
- Show: "✓ Task X updated successfully!"

**Delete Task Criteria:**
- Prompt for ID
- Confirm: "Delete 'Title'? (y/n): "
- Remove only if user types 'y'
- Show: "✓ Task X deleted successfully!"

**Mark Complete Criteria:**
- Prompt for ID
- Toggle status (pending ↔ completed)
- Update updated_at
- Show: "✓ Task X marked as [status]!"

### 4. Validation Rules

**Title:**
- Required (cannot be empty)
- 1-200 characters
- Whitespace trimmed
- Error: "Error: Title must be 1-200 characters"

**Description:**
- Optional
- Max 1000 characters
- Empty becomes None
- Error: "Error: Description cannot exceed 1000 characters"

**Task ID:**
- Must be positive integer
- Must exist in list
- Error: "Error: Task [ID] not found"

### 5. Error Handling
List all error cases:
- Invalid menu choice
- Empty title
- Title too long
- Description too long
- Task ID not found
- Non-numeric ID
- No fields to update

### 6. Out of Scope
NOT included in Phase I:
- Persistent storage
- Task filtering
- Task priorities
- Due dates
- Search functionality

Format as detailed Markdown with clear sections.

## Response snapshot

I've created the feature specification file for the Todo Console App task CRUD operations as requested. The specification includes:

1. Five user stories for the core features (Add, View, Update, Delete, Mark Complete)
2. Detailed functional requirements covering all acceptance criteria
3. Key entities definition
4. Success criteria that are measurable and technology-agnostic
5. Edge cases handling
6. Validation rules for all input parameters

I also created a quality checklist to validate the specification completeness. The spec follows the template structure and incorporates all the requirements you specified, focusing on user value and business needs while avoiding implementation details.

## Outcome

- ✅ Impact: Created comprehensive feature specification for task CRUD operations
- 🧪 Tests: Manual validation of spec against requirements
- 📁 Files: specs/features/task-crud.md, specs/features/checklists/requirements.md
- 🔁 Next prompts: Ready for planning phase (/sp.plan)
- 🧠 Reflection: The specification covers all required functionality and sets up the foundation for the Todo Console App Phase I implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase