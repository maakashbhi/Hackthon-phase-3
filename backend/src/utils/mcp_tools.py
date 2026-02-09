from typing import Dict, Any, Optional
from sqlmodel import Session
from ..models.todo import TodoCreate, TodoUpdate, StatusEnum
from ..services.todo_service import create_todo, get_todos, update_todo, delete_todo
from ..database import get_session
from contextlib import contextmanager
from datetime import datetime


class TodoTools:
    """
    MCP (Multi-Chat Protocol) tools for todo operations.
    These tools are called by the AI agent to perform actual operations.
    """
    
    @staticmethod
    def add_todo(user_id: int, **kwargs) -> Dict[str, Any]:
        """
        Add a new todo for the user.
        Args:
            user_id: ID of the user who owns the todo
            **kwargs: Todo parameters (title, description, priority, due_date)
        Returns:
            Dictionary with result of the operation
        """
        try:
            # Create a TodoCreate object from the arguments
            todo_data = TodoCreate(
                title=kwargs.get('title'),
                description=kwargs.get('description'),
                priority=kwargs.get('priority', 'medium'),
                due_date=datetime.fromisoformat(kwargs['due_date']) if kwargs.get('due_date') else None,
                status='pending'
            )
            
            # Get a database session
            db_gen = get_session()
            db_session = next(db_gen)
            
            try:
                # Call the service to create the todo
                created_todo = create_todo(db_session=db_session, todo_create=todo_data, user_id=user_id)
                
                return {
                    "success": True,
                    "message": f"Todo '{created_todo.title}' added successfully",
                    "todo": {
                        "id": created_todo.id,
                        "title": created_todo.title,
                        "description": created_todo.description,
                        "priority": created_todo.priority.value,
                        "due_date": created_todo.due_date.isoformat() if created_todo.due_date else None,
                        "status": created_todo.status.value
                    }
                }
            finally:
                db_session.close()
                # Close the generator
                try:
                    next(db_gen)
                except StopIteration:
                    pass
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to add todo: {str(e)}"
            }
    
    @staticmethod
    def list_todos(user_id: int, filter_param: Optional[str] = None) -> Dict[str, Any]:
        """
        List todos for the user with optional filter.
        Args:
            user_id: ID of the user whose todos to list
            filter_param: Optional filter ('pending', 'completed', 'all')
        Returns:
            Dictionary with list of todos
        """
        try:
            # Get a database session
            db_gen = get_session()
            db_session = next(db_gen)
            
            try:
                # Call the service to get todos
                todos = get_todos(db_session=db_session, user_id=user_id)
                
                # Apply filter if specified
                if filter_param == 'pending':
                    filtered_todos = [todo for todo in todos if todo.status == StatusEnum.pending]
                elif filter_param == 'completed':
                    filtered_todos = [todo for todo in todos if todo.status == StatusEnum.completed]
                else:
                    filtered_todos = todos  # Default to all
                
                # Convert todos to dictionaries
                todos_data = []
                for todo in filtered_todos:
                    todos_data.append({
                        "id": todo.id,
                        "title": todo.title,
                        "description": todo.description,
                        "priority": todo.priority.value,
                        "due_date": todo.due_date.isoformat() if todo.due_date else None,
                        "status": todo.status.value
                    })
                
                return {
                    "success": True,
                    "message": f"Found {len(todos_data)} {filter_param or 'all'} todos",
                    "todos": todos_data
                }
            finally:
                db_session.close()
                # Close the generator
                try:
                    next(db_gen)
                except StopIteration:
                    pass
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to list todos: {str(e)}"
            }
    
    @staticmethod
    def update_todo(user_id: int, id: int, **kwargs) -> Dict[str, Any]:
        """
        Update an existing todo.
        Args:
            user_id: ID of the user who owns the todo
            id: ID of the todo to update
            **kwargs: Fields to update (title, description, priority, due_date, status)
        Returns:
            Dictionary with result of the operation
        """
        try:
            # Get a database session
            db_gen = get_session()
            db_session = next(db_gen)
            
            try:
                # First, verify that the todo belongs to the user
                from sqlmodel import select
                from ..models.todo import Todo
                from ..models.user import User
                
                todo = db_session.get(Todo, id)
                
                if not todo:
                    return {
                        "success": False,
                        "error": "Todo not found"
                    }
                
                if todo.user_id != user_id:
                    return {
                        "success": False,
                        "error": "Not authorized to update this todo"
                    }
                
                # Prepare update data
                update_data = {}
                for field in ['title', 'description', 'priority', 'due_date', 'status']:
                    if field in kwargs and kwargs[field] is not None:
                        if field == 'due_date' and kwargs[field]:
                            update_data[field] = datetime.fromisoformat(kwargs[field])
                        else:
                            update_data[field] = kwargs[field]
                
                # Create TodoUpdate object
                todo_update = TodoUpdate(**update_data)
                
                # Call the service to update the todo
                updated_todo = update_todo(
                    db_session=db_session, 
                    todo_id=id, 
                    todo_update=todo_update, 
                    user_id=user_id
                )
                
                return {
                    "success": True,
                    "message": f"Todo '{updated_todo.title}' updated successfully",
                    "todo": {
                        "id": updated_todo.id,
                        "title": updated_todo.title,
                        "description": updated_todo.description,
                        "priority": updated_todo.priority.value,
                        "due_date": updated_todo.due_date.isoformat() if updated_todo.due_date else None,
                        "status": updated_todo.status.value
                    }
                }
            finally:
                db_session.close()
                # Close the generator
                try:
                    next(db_gen)
                except StopIteration:
                    pass
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to update todo: {str(e)}"
            }
    
    @staticmethod
    def complete_todo(user_id: int, id: int) -> Dict[str, Any]:
        """
        Mark a todo as completed.
        Args:
            user_id: ID of the user who owns the todo
            id: ID of the todo to mark as completed
        Returns:
            Dictionary with result of the operation
        """
        try:
            # Get a database session
            db_gen = get_session()
            db_session = next(db_gen)
            
            try:
                # First, verify that the todo belongs to the user
                from sqlmodel import select
                from ..models.todo import Todo
                
                todo = db_session.get(Todo, id)
                
                if not todo:
                    return {
                        "success": False,
                        "error": "Todo not found"
                    }
                
                if todo.user_id != user_id:
                    return {
                        "success": False,
                        "error": "Not authorized to update this todo"
                    }
                
                # Update the status to completed
                todo_update = TodoUpdate(status=StatusEnum.completed)
                updated_todo = update_todo(
                    db_session=db_session, 
                    todo_id=id, 
                    todo_update=todo_update, 
                    user_id=user_id
                )
                
                return {
                    "success": True,
                    "message": f"Todo '{updated_todo.title}' marked as completed",
                    "todo": {
                        "id": updated_todo.id,
                        "title": updated_todo.title,
                        "status": updated_todo.status.value
                    }
                }
            finally:
                db_session.close()
                # Close the generator
                try:
                    next(db_gen)
                except StopIteration:
                    pass
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to complete todo: {str(e)}"
            }
    
    @staticmethod
    def delete_todo(user_id: int, id: int) -> Dict[str, Any]:
        """
        Delete a todo.
        Args:
            user_id: ID of the user who owns the todo
            id: ID of the todo to delete
        Returns:
            Dictionary with result of the operation
        """
        try:
            # Get a database session
            db_gen = get_session()
            db_session = next(db_gen)
            
            try:
                # Call the service to delete the todo
                success = delete_todo(db_session=db_session, todo_id=id, user_id=user_id)
                
                if success:
                    return {
                        "success": True,
                        "message": "Todo deleted successfully"
                    }
                else:
                    return {
                        "success": False,
                        "error": "Todo not found or not authorized to delete"
                    }
            finally:
                db_session.close()
                # Close the generator
                try:
                    next(db_gen)
                except StopIteration:
                    pass
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to delete todo: {str(e)}"
            }


# Create an instance of the tools
todo_tools = TodoTools()