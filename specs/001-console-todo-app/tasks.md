---
description: "Task list for console todo application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks are included as specified in the requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with pyproject.toml using UV
- [x] T003 [P] Configure basic project files (README.md, .gitignore)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create todo data model in src/models/todo_model.py
- [x] T005 [P] Create todo service interface in src/services/todo_service.py
- [x] T006 Create in-memory storage structure in todo service
- [x] T007 Create basic CLI interface in src/cli/console_ui.py
- [x] T008 Create main application entry point in src/main.py
- [x] T009 Setup basic error handling infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo tasks to their in-memory list with a description

**Independent Test**: Can be fully tested by running the add command with a task description and verifying the task appears in the list of todos.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for adding todo task in tests/unit/test_todo_service.py
- [x] T011 [P] [US1] Integration test for add command in tests/integration/test_end_to_end.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Create TodoTask model with id, title, completed in src/models/todo_model.py
- [x] T013 [P] [US1] Implement TodoService.add_task() method in src/services/todo_service.py
- [x] T014 [US1] Implement add command handler in src/cli/console_ui.py
- [x] T015 [US1] Connect add command to service in src/main.py
- [x] T016 [US1] Add validation for empty task descriptions in src/services/todo_service.py
- [x] T017 [US1] Add auto-incrementing ID assignment in src/services/todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Tasks (Priority: P1)

**Goal**: Enable users to see all their current todo tasks with their status and IDs

**Independent Test**: Can be fully tested by adding tasks and then using the view command to see the complete list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for viewing todo tasks in tests/unit/test_todo_service.py
- [x] T019 [P] [US2] Integration test for view command in tests/integration/test_end_to_end.py

### Implementation for User Story 2

- [x] T020 [P] [US2] Implement TodoService.get_all_tasks() method in src/services/todo_service.py
- [x] T021 [US2] Implement view command handler in src/cli/console_ui.py
- [x] T022 [US2] Connect view command to service in src/main.py
- [x] T023 [US2] Format task display with ID, status, and description in src/cli/console_ui.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo Task as Complete (Priority: P2)

**Goal**: Enable users to mark a specific todo task as completed using the task ID

**Independent Test**: Can be fully tested by adding a task, marking it complete, and then viewing to confirm the status change.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US3] Unit test for marking task complete in tests/unit/test_todo_service.py
- [x] T025 [P] [US3] Integration test for complete command in tests/integration/test_end_to_end.py

### Implementation for User Story 3

- [x] T026 [P] [US3] Implement TodoService.mark_task_complete() method in src/services/todo_service.py
- [x] T027 [US3] Implement complete command handler in src/cli/console_ui.py
- [x] T028 [US3] Connect complete command to service in src/main.py
- [x] T029 [US3] Add validation for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo Task Description (Priority: P3)

**Goal**: Enable users to modify the description of an existing todo task using task ID and new description

**Independent Test**: Can be fully tested by adding a task, updating its description, and then viewing to confirm the change.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US4] Unit test for updating task description in tests/unit/test_todo_service.py
- [x] T031 [P] [US4] Integration test for update command in tests/integration/test_end_to_end.py

### Implementation for User Story 4

- [x] T032 [P] [US4] Implement TodoService.update_task() method in src/services/todo_service.py
- [x] T033 [US4] Implement update command handler in src/cli/console_ui.py
- [x] T034 [US4] Connect update command to service in src/main.py
- [x] T035 [US4] Add validation for non-existent task IDs and empty descriptions in src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo Task (Priority: P3)

**Goal**: Enable users to remove a todo task from their list using the task ID

**Independent Test**: Can be fully tested by adding tasks, deleting one, and then viewing to confirm it's no longer in the list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T036 [P] [US5] Unit test for deleting todo task in tests/unit/test_todo_service.py
- [x] T037 [P] [US5] Integration test for delete command in tests/integration/test_end_to_end.py

### Implementation for User Story 5

- [x] T038 [P] [US5] Implement TodoService.delete_task() method in src/services/todo_service.py
- [x] T039 [US5] Implement delete command handler in src/cli/console_ui.py
- [x] T040 [US5] Connect delete command to service in src/main.py
- [x] T041 [US5] Add validation for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T042 [P] Add help command implementation in src/cli/console_ui.py and src/main.py
- [x] T043 [P] Add quit/exit command implementation in src/cli/console_ui.py and src/main.py
- [x] T044 [P] Add error handling for invalid commands in src/cli/console_ui.py
- [x] T045 [P] Add input validation for all commands in src/cli/console_ui.py
- [x] T046 [P] Documentation updates in README.md
- [x] T047 [P] Additional unit tests in tests/unit/
- [x] T048 [P] Run quickstart validation from quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence