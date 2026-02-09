---
id: 1
title: Update Project Constitution
stage: constitution
date: 2026-02-07
surface: agent
model: Qwen
feature: hackathon-phase-2
branch: main
user: user
command: /sp.constitution
labels: [constitution, hackathon, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - D:\phase-ii\.specify\memory\constitution.md
tests: []
---

## Prompt

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution
Project: Hackathon II - Phase 2 - Todo Full-Stack Web Application
(Evolution from Phase 1 CLI Todo to secure multi-user web app)

Core Principles:
- Strict Spec-Driven Development: All code must be generated by Claude Code (or compatible agent) from detailed Markdown specification files. Manual coding is not allowed except for very small post-generation fixes.
- Security First: JWT authentication, input validation, hashed passwords, user data isolation enforced at every layer.
- Mobile-First Design: UI must be fully responsive and usable on small screens (minimum 320px width) up to desktop.
- Clarity & Clean Code: Use TypeScript in frontend, type hints in backend, meaningful variable names, consistent formatting.
- Traceability: Every generated file must be traceable back to its originating spec file. All Claude Code generations should be logged in CLAUDE.md.
- Performance & Reliability: Fast API responses, no blocking operations, proper error handling with user-friendly messages.
- No Magic: All behavior (auth, data scoping, validation) must be explicitly defined in specs.

Key Standards:
Tech Stack (fixed for Phase 2):
- Frontend: Next.js 14 or 15 (App Router), TypeScript, Tailwind CSS, shadcn/ui components recommended
- Backend: FastAPI (Python 3.11+), SQLModel for models and ORM
- Database: Neon serverless PostgreSQL (connection string from environment variable DATABASE_URL)
- Authentication: JWT (JSON Web Tokens), secure httpOnly cookies preferred over localStorage
- Form handling: react-hook-form + zod
- API client: fetch or axios with interceptors for auth headers
- Notifications: sonner or react-hot-toast for success/error messages

Authentication Rules:
- Endpoints: POST /auth/signup, POST /auth/login, POST /auth/logout
- Signup: email + password → create user with hashed password
- Login: return JWT access token
- All /todos endpoints must be protected → validate JWT and attach current_user
- Passwords must be hashed (use passlib.bcrypt or equivalent)
- No plain text passwords in database or logs

Todo Data Model:
- User: id, email (unique), hashed_password, created_at
- Todo: id, user_id (foreign key to User), title (str, required, max 200), description (str, optional), priority (high/medium/low), due_date (datetime, optional), status (pending/completed), created_at, updated_at
- All timestamps automatically set on create/update

API Standards:
- RESTful routes under /todos:
  - GET /todos → list current user's todos
  - POST /todos → create new todo
  - GET /todos/{id} → get single todo (must belong to user)
  - PUT /tos/{id} → update todo
  - DELETE /todos/{id} → delete todo
- All responses: consistent JSON shape { success: bool, data?: any, error?: string }
- Protected endpoints: use FastAPI Depends() with JWT validation
- CORS: allow frontend origin (Vercel domain in production)

Frontend UI Standards:
- Pages: /login, /signup, / (protected dashboard with todo list)
- Todo list: show title, priority badge (color-coded), due date (red if overdue), checkbox for complete, delete button
- Add / Edit: form in modal or page with validation feedback
- Loading states, error toasts, success toasts
- Responsive layout: grid or flex, works on mobile (touch friendly)
- Optional bonus: dark mode toggle, simple search/filter

Constraints:
- All data stored in Neon PostgreSQL — no localStorage or in-memory only
- Todos must be isolated per user (WHERE user_id = current_user.id in every query)
- No external auth services (Google, GitHub etc.) — custom email/password + JWT only
- Keep scope realistic for hackathon phase: focus on core CRUD + auth + persistence

Success Criteria:
- Complete end-to-end flow: signup → login → create/read/update/delete todos → logout → login again sees same data
- Data is user-specific (creating account B does not see account A todos)
- No obvious security issues (test with two browsers / users)
- 90%+ of code generated from specs via Claude Code
- Application can be deployed (Vercel for frontend, Render/Railway for backend)
- Meets Phase 2 hackathon requirements: full-stack, persistent storage, authentication, mobile-first

Always follow this constitution when generating, reviewing or modifying code and specs for Phase 2.
Any deviation must be explicitly justified and corrected.

## Response snapshot

I've successfully updated the project constitution at `.specify/memory/constitution.md` based on the provided principles for the Hackathon II - Phase 2 project. Here's a summary:

New version: 1.0.0 (initial version for this project)
Bump rationale: Creating the initial constitution for the Hackathon II - Phase 2 project

Files updated:
- D:\phase-ii\.specify\memory\constitution.md

The constitution now includes:
- Core Principles (Spec-Driven Development, Security First, Mobile-First Design, etc.)
- Key Standards (Tech Stack for frontend/backend)
- Authentication Rules
- Todo Data Model specifications
- API Standards
- Frontend UI Standards
- Constraints
- Success Criteria
- Governance section

The document follows all formatting requirements with proper headings and structure, and all placeholder tokens from the original template have been replaced with specific information for this project.

Suggested commit message: `docs: create constitution for Hackathon II - Phase 2 Todo App v1.0.0`

## Outcome

- ✅ Impact: Created comprehensive project constitution for Hackathon II - Phase 2
- 🧪 Tests: No tests required for constitution creation
- 📁 Files: Updated constitution.md with project-specific principles
- 🔁 Next prompts: Ready for feature specification and planning
- 🧠 Reflection: Constitution provides clear guidelines for development

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution creation
- Next experiment (smallest change to try): Begin feature specification based on constitution