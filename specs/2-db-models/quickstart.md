# Quickstart Guide: Database Models for Users and Todos

## Overview
This guide provides instructions for setting up and using the database models for users and todos with SQLModel and Neon PostgreSQL.

## Prerequisites
- Python 3.11+
- PostgreSQL (or Neon serverless PostgreSQL account)
- Environment variables configured (DATABASE_URL)

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://username:password@host:port/database_name"
```

### 3. Database Setup
```bash
# From the backend directory with activated virtual environment
python -m src.database.init_db
```

## Using the Database Models

### 1. Import the Models
```python
from src.models.user import User
from src.models.todo import Todo, PriorityEnum, StatusEnum
```

### 2. Creating a User
```python
from sqlmodel import Session
from src.database import get_session
from src.models.user import User

# Create a new user
new_user = User(
    email="user@example.com",
    hashed_password="hashed_password_here"
)

# Save to database
with Session(engine) as session:
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
```

### 3. Creating a Todo
```python
from src.models.todo import Todo, PriorityEnum, StatusEnum

# Create a new todo
new_todo = Todo(
    title="Sample Todo",
    description="Sample description",
    priority=PriorityEnum.medium,
    due_date=datetime.now() + timedelta(days=7),
    status=StatusEnum.pending,
    user_id=1  # ID of the user who owns this todo
)

# Save to database
with Session(engine) as session:
    session.add(new_todo)
    session.commit()
    session.refresh(new_todo)
```

### 4. Querying User's Todos
```python
from sqlmodel import Session, select

# Get all todos for a specific user
with Session(engine) as session:
    todos = session.exec(
        select(Todo).where(Todo.user_id == user_id)
    ).all()
```

### 5. Updating a Todo
```python
from sqlmodel import Session, select

# Update a specific todo
with Session(engine) as session:
    todo = session.exec(
        select(Todo).where(Todo.id == todo_id)
    ).first()
    
    if todo:
        todo.title = "Updated Title"
        todo.status = StatusEnum.completed
        session.add(todo)
        session.commit()
        session.refresh(todo)
```

### 6. Deleting a Todo
```python
from sqlmodel import Session, select

# Delete a specific todo
with Session(engine) as session:
    todo = session.exec(
        select(Todo).where(Todo.id == todo_id)
    ).first()
    
    if todo:
        session.delete(todo)
        session.commit()
```

## Environment Variables

### Backend
- `DATABASE_URL`: PostgreSQL connection string for Neon database

## Troubleshooting

### Common Issues
1. **Database Connection Error**: Verify DATABASE_URL is correctly set
2. **Foreign Key Constraint Error**: Ensure referenced user exists before creating todo
3. **Validation Error**: Check that all required fields are provided and meet validation criteria

### Resetting the Database
```bash
# From the backend directory
python -m src.database.reset_db
```

## Security Notes
- Never expose raw database credentials in code
- Always use parameterized queries to prevent SQL injection
- Passwords should always be hashed before storing in the database
- Implement proper user authentication before allowing database operations