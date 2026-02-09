# Data Model: Database Models for Users and Todos

## User Entity
Represents a registered user in the system with authentication details.

### Fields
- **id**: Integer (Primary Key, Auto-generated)
- **email**: String (Unique, Required, Max length: 100)
- **hashed_password**: String (Required, Max length: 255)
- **created_at**: DateTime (Auto-generated on creation)

### Relationships
- **todos**: One-to-Many relationship with Todo entity (User can have many todos)

### Validation Rules
- Email must follow standard email format
- Email must be unique across all users
- Password must be hashed before storage (never store plaintext)
- Email and password required for registration

### Constraints
- Email uniqueness constraint at database level
- Proper indexing on email field for efficient lookups

## Todo Entity
Represents a todo item owned by a specific user.

### Fields
- **id**: Integer (Primary Key, Auto-generated)
- **user_id**: Integer (Foreign Key to User.id, Required)
- **title**: String (Required, Max length: 200)
- **description**: String (Optional, Max length: 500)
- **priority**: String (Enum: 'high', 'medium', 'low', Default: 'medium')
- **due_date**: DateTime (Optional)
- **status**: String (Enum: 'pending', 'completed', Default: 'pending')
- **created_at**: DateTime (Auto-generated on creation)
- **updated_at**: DateTime (Auto-generated on update)

### Relationships
- **user**: Many-to-One relationship with User entity (Todo belongs to one user)

### Validation Rules
- Title is required and must be less than 200 characters
- User_id must reference an existing user
- Priority must be one of the allowed values ('high', 'medium', 'low')
- Status must be one of the allowed values ('pending', 'completed')
- Only the owning user can access or modify the todo

### Constraints
- Foreign key constraint linking user_id to User.id
- Proper indexing on user_id for efficient filtering by user
- Index on status for efficient querying by completion status
- Index on due_date for efficient querying by deadline

## Database Schema Considerations

### Indexing Strategy
- Primary indexes on id fields for both entities
- Unique index on User.email
- Index on Todo.user_id for efficient user-based queries
- Composite index on (Todo.user_id, Todo.status) for common filtering patterns

### Security Measures
- Passwords stored as bcrypt hashes, never in plaintext
- Foreign key constraints to maintain referential integrity
- User data isolation through user_id filtering in all queries

### Performance Optimizations
- Proper indexing to support common query patterns
- Efficient relationship mapping for join operations
- Consideration for future partitioning if dataset grows significantly