---

description: "Task list for protected dashboard page feature"
---

# Tasks: Protected Dashboard Page

**Input**: Design documents from `/specs/3-protected-dashboard/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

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

- [X] T001 Create frontend project structure with Next.js dependencies
- [X] T002 Set up Tailwind CSS configuration
- [X] T003 [P] Configure linting and formatting tools for TypeScript

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create basic API client with auth interceptor in frontend/src/services/apiClient.ts
- [X] T005 [P] Define todo type/interface in frontend/src/types/todo.ts
- [X] T006 Create todo service functions in frontend/src/services/todoService.ts
- [X] T007 Set up protected route component in frontend/src/components/ProtectedRoute/ProtectedRoute.tsx
- [X] T008 Create reusable UI components (button, dialog, form, input, label, skeleton, toast) in frontend/src/components/ui/
- [X] T009 Create validation schemas using zod in frontend/src/lib/validations.ts
- [X] T010 Create custom hooks (useTodos, useAuth) in frontend/src/hooks/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View Personal Todo List (Priority: P1) 🎯 MVP

**Goal**: Enable authenticated users to access their dashboard and view their personal todo list

**Independent Test**: An authenticated user can navigate to the dashboard and see their list of todos with all required information displayed properly.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T011 [P] [US1] Unit test for TodoList component in frontend/tests/unit/TodoList.test.tsx
- [ ] T012 [P] [US1] Contract test for GET /todos in backend/tests/contract/test_todos.py

### Implementation for User Story 1

- [X] T013 [P] [US1] Create TodoItem component in frontend/src/components/TodoList/TodoItem.tsx
- [X] T014 [P] [US1] Create TodoList component in frontend/src/components/TodoList/TodoList.tsx
- [X] T015 [US1] Create dashboard page in frontend/src/app/dashboard/page.tsx
- [X] T016 [US1] Implement todo fetching logic in useTodos hook
- [X] T017 [US1] Add loading skeletons to TodoList component
- [X] T018 [US1] Implement color-coded priority badges
- [X] T019 [US1] Highlight overdue due dates in red
- [X] T020 [US1] Add empty state handling for when user has no todos

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Manage Todo Items (Priority: P1)

**Goal**: Enable users to mark todos as complete, delete them, and add new todos

**Independent Test**: A user can interact with their todos by marking them complete, deleting them, and adding new ones.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T021 [P] [US2] Unit test for TodoModal component in frontend/tests/unit/TodoModal.test.tsx
- [ ] T022 [P] [US2] Contract test for POST /todos in backend/tests/contract/test_todos.py
- [ ] T023 [P] [US2] Contract test for PUT /todos/{id} in backend/tests/contract/test_todos.py
- [ ] T024 [P] [US2] Contract test for DELETE /todos/{id} in backend/tests/contract/test_todos.py

### Implementation for User Story 2

- [X] T025 [P] [US2] Create TodoModal component in frontend/src/components/TodoList/TodoModal.tsx
- [X] T026 [US2] Add checkbox functionality to mark todos as complete/incomplete
- [X] T027 [US2] Add delete button functionality to TodoItem component
- [X] T028 [US2] Implement add new todo functionality with modal
- [X] T029 [US2] Connect TodoModal form to todoService for create/update operations
- [X] T030 [US2] Add optimistic updates for better UX
- [X] T031 [US2] Add refresh functionality after todo operations

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Form Validation and Feedback (Priority: P2)

**Goal**: Provide appropriate validation feedback and notifications when adding or editing todos

**Independent Test**: When a user submits invalid data, they receive appropriate validation messages, and when actions succeed or fail, they receive appropriate notifications.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T032 [P] [US3] Unit test for form validation in frontend/tests/unit/validation.test.ts
- [ ] T033 [P] [US3] Unit test for toast notifications in frontend/tests/unit/Toast.test.tsx

### Implementation for User Story 3

- [X] T034 [P] [US3] Integrate react-hook-form with zod validation in TodoModal
- [X] T035 [US3] Add client-side validation to TodoModal form
- [X] T036 [US3] Implement error toast notifications using sonner
- [X] T037 [US3] Implement success toast notifications using sonner
- [X] T038 [US3] Add error handling for API failures
- [X] T039 [US3] Add form validation error display

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T040 [P] Documentation updates in docs/
- [ ] T041 Code cleanup and refactoring
- [ ] T042 Performance optimization across all stories
- [ ] T043 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T044 Security hardening
- [ ] T045 Run quickstart.md validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Depends on US1 components
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 and US2 components

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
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

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for TodoList component in frontend/tests/unit/TodoList.test.tsx"
Task: "Contract test for GET /todos in backend/tests/contract/test_todos.py"

# Launch all components for User Story 1 together:
Task: "Create TodoItem component in frontend/src/components/TodoList/TodoItem.tsx"
Task: "Create TodoList component in frontend/src/components/TodoList/TodoList.tsx"
```

---

## Implementation Strategy

### MVP First (User Stories 1 and 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (View todos)
4. Complete Phase 4: User Story 2 (Manage todos)
5. **STOP and VALIDATE**: Test viewing and managing todos independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (View todos!)
3. Add User Story 2 → Test independently → Deploy/Demo (Manage todos!)
4. Add User Story 3 → Test independently → Deploy/Demo (Validation & feedback!)
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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