# Data Model: Secure User Authentication

## User Entity
Represents a registered user in the system with authentication details.

### Fields
- **id**: Integer (Primary Key, Auto-generated)
- **email**: String (Unique, Required, Max length: 100)
- **hashed_password**: String (Required, Max length: 255)
- **created_at**: DateTime (Auto-generated on creation)
- **updated_at**: DateTime (Auto-generated on update)

### Relationships
- **todos**: One-to-Many relationship with Todo entity (User can have many todos)

### Validation Rules
- Email must follow standard email format
- Email must be unique across all users
- Password must be hashed before storage (never store plaintext)
- Email and password required for registration

## JWT Token
Represents the authentication token issued to users upon successful login.

### Properties
- **access_token**: String (JWT token string)
- **token_type**: String (Fixed value: "bearer")
- **expires_in**: Integer (Token expiration time in seconds)

### Validation Rules
- Token must be validated against secret key
- Token must not be expired
- Token must be properly formatted JWT

## Todo Entity (Related)
Represents a todo item owned by a user.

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
- Priority must be one of the allowed values
- Status must be one of the allowed values
- Only the owning user can access or modify the todo