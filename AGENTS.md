# Todo Console App Constitution

## Core Principles

### I. Spec-Driven Development
Every feature and code change must originate from a specification; No implementation without a corresponding spec document; Specifications must detail inputs, outputs, error conditions, and acceptance criteria before any coding begins.

### II. Simplicity and Readability  
Code must be immediately understandable; Favor straightforward implementations over clever optimizations; All functions should serve a clear, singular purpose; Maintain minimal cognitive load for other developers reading the code.

### III. Type Safety
All functions must include type hints for parameters and return values; Use appropriate type annotations for data structures (List, Dict, Optional, etc.); Leverage static type checking (mypy or similar) to catch type errors at build time.

### IV. Comprehensive Error Handling
Every function must handle expected error conditions gracefully; Use appropriate exception handling with specific exception types; Provide meaningful error messages to end users that guide them toward resolution.

### V. User-Friendly Experience
All user-facing messages must be clear and informative; Implement consistent UI patterns throughout the application; Design intuitive navigation and workflow for the console interface; Use appropriate formatting and visual cues to enhance usability.

## Technical Constraints

Python 3.13+ compatibility required for all code
Standard library only - no external dependencies
In-memory storage using Python lists and objects
Support for Windows, macOS, and Linux platforms
Maximum memory usage under 50MB for typical usage

## Task Data Model

The Task structure consists of:
- id (int, auto-incremented, unique identifier)
- title (str, 1-200 characters, required field)
- description (str or None, maximum 1000 characters, optional)
- completed (bool, default False, indicates task completion status)
- created_at (datetime, timestamp when task was created)
- updated_at (datetime or None, timestamp of last modification or None initially)

## Code Standards

Type hints required on all function signatures
Docstrings required for all modules, classes, and functions
Snake_case naming convention for all variables and functions
Functions limited to maximum 50 lines of code
Prefer early returns over deeply nested conditionals
Meaningful variable names that clearly express intent
Clear separation of concerns between modules
Comprehensive inline comments for complex logic

## Project Structure

```
src/
├── main.py        # Main menu and UI logic
├── task_manager.py # CRUD operations for tasks
├── models.py       # Task dataclass definition
└── utils.py        # Input validation and helper functions
```

## UI Standards

Menu system presents numbered options (1, 2, 3...) with clear descriptions
Input prompts use consistent formatting: "Enter task title: "
Confirmation required for destructive actions (delete/update operations)
Error messages prefixed with "Error: " followed by actionable information
Success messages begin with checkmark symbol ✓ followed by success information
Progress indicators for operations that may take time

## Testing Approach

Manual testing required for all five core features
Test boundaries for input validation (min/max lengths)
Test error conditions and invalid inputs
Verify correct behavior of each CRUD operation
Edge cases tested: empty lists, invalid IDs, duplicate operations

## Agent Rules

### What agents MUST do:
- Read this AGENTS.md file completely before any code changes
- Follow all coding standards and conventions outlined in this document
- Include type hints on all functions and class definitions
- Write comprehensive docstrings for modules, classes, and functions
- Validate all inputs before processing
- Handle exceptions appropriately with meaningful error messages
- Maintain backward compatibility for existing functionality

### What agents MUST NOT do:
- Generate any code without referencing this constitution
- Skip validation checks for user inputs
- Ignore error handling requirements
- Use external dependencies outside the Python standard library
- Modify the data model without appropriate specification updates
- Create functions exceeding the 50-line limit

## Governance

This constitution supersedes all other coding practices and guidelines; All code must comply with the standards herein; Amendments to this constitution require explicit approval and corresponding updates to implementation; Features must align with the 5-core-feature specification (Add, Delete, Update, View, Mark Complete).

**Version**: 1.0.0 | **Ratified**: 2025-01-10 | **Last Amended**: 2025-01-10