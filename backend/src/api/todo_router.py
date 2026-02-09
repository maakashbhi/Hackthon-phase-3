from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List, Dict, Any
from ..database import get_session
from ..models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from ..models.user import User
from .auth_router import get_current_user


todo_router = APIRouter()


@todo_router.get("/", response_model=Dict[str, Any])
def get_todos(
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Retrieve the current user's todos.
    """
    todos = db_session.exec(
        select(Todo).where(Todo.user_id == current_user.id)
    ).all()
    
    return {
        "success": True,
        "data": {
            "todos": todos
        }
    }


@todo_router.post("/", response_model=Dict[str, Any])
def create_todo(
    todo_data: TodoCreate,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Create a new todo for the current user.
    """
    # Create new todo with the current user's ID
    db_todo = Todo.model_validate(todo_data)
    db_todo.user_id = current_user.id
    
    db_session.add(db_todo)
    db_session.commit()
    db_session.refresh(db_todo)
    
    return {
        "success": True,
        "data": {
            "todo": db_todo
        }
    }


@todo_router.get("/{id}", response_model=Dict[str, Any])
def get_todo(
    id: int,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Retrieve a specific todo belonging to the current user.
    """
    todo = db_session.get(Todo, id)
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    if todo.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this todo"
        )
    
    return {
        "success": True,
        "data": {
            "todo": todo
        }
    }


@todo_router.put("/{id}", response_model=Dict[str, Any])
def update_todo(
    id: int,
    todo_data: TodoUpdate,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Update a specific todo belonging to the current user.
    """
    todo = db_session.get(Todo, id)
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    if todo.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this todo"
        )
    
    # Update the todo with the provided data
    update_data = todo_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)
    
    db_session.add(todo)
    db_session.commit()
    db_session.refresh(todo)
    
    return {
        "success": True,
        "data": {
            "todo": todo
        }
    }


@todo_router.delete("/{id}", response_model=Dict[str, Any])
def delete_todo(
    id: int,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Delete a specific todo belonging to the current user.
    """
    todo = db_session.get(Todo, id)
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    if todo.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this todo"
        )
    
    db_session.delete(todo)
    db_session.commit()
    
    return {
        "success": True,
        "data": {
            "message": "Todo deleted successfully"
        }
    }