# Data Model: AI-Powered Todo Chatbot

## Entities

### Conversation
- **id**: integer (primary key, auto-increment)
- **user_id**: integer (foreign key to User.id, required)
- **title**: string (max 200 chars, required)
- **created_at**: datetime (default: current timestamp)
- **updated_at**: datetime (default: current timestamp, updates on modification)
- **Relationships**: 
  - Belongs to User (many-to-one)
  - Has many Messages (one-to-many)

### Message
- **id**: integer (primary key, auto-increment)
- **conversation_id**: integer (foreign key to Conversation.id, required)
- **role**: enum (values: "user", "assistant", "tool", required)
- **content**: string (max 5000 chars, required)
- **timestamp**: datetime (default: current timestamp)
- **Relationships**:
  - Belongs to Conversation (many-to-one)

### User (Extended from Phase 2)
- **id**: integer (primary key, auto-increment)
- **email**: string (max 100 chars, unique, indexed, required)
- **hashed_password**: string (max 255 chars, required)
- **created_at**: datetime (default: current timestamp)
- **updated_at**: datetime (default: current timestamp, updates on modification)
- **Relationships**:
  - Has many Conversations (one-to-many)
  - Has many Todos (one-to-many)

### Todo (From Phase 2 - Unchanged)
- **id**: integer (primary key, auto-increment)
- **user_id**: integer (foreign key to User.id, required)
- **title**: string (max 200 chars, min 1 char, required)
- **description**: string (max 500 chars, nullable)
- **priority**: enum (values: "high", "medium", "low", default: "medium")
- **due_date**: datetime (nullable)
- **status**: enum (values: "pending", "completed", default: "pending")
- **created_at**: datetime (default: current timestamp)
- **updated_at**: datetime (default: current timestamp, updates on modification)
- **Relationships**:
  - Belongs to User (many-to-one)

## Validation Rules

### Conversation
- Title must be 1-200 characters
- Must belong to a valid user
- Created and updated timestamps are automatically managed

### Message
- Content must be 1-5000 characters
- Must belong to a valid conversation
- Role must be one of: "user", "assistant", "tool"
- Timestamp is automatically set when created

### User
- Email must be unique and valid format
- Password must be properly hashed
- Created and updated timestamps are automatically managed

### Todo
- Title must be 1-200 characters
- Must belong to a valid user
- Priority must be one of: "high", "medium", "low"
- Status must be one of: "pending", "completed"
- Created and updated timestamps are automatically managed

## State Transitions

### Todo Status
- Initial: "pending"
- Transition to "completed" when marked as done
- Transition back to "pending" if unmarked

## Indexes
- User.email: unique index for authentication
- Conversation.user_id: index for user-based queries
- Message.conversation_id: index for conversation-based queries
- Message.timestamp: index for chronological ordering