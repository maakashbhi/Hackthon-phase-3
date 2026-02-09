from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict, Any, List
from ..database import get_session
from ..models.conversation import Conversation, ConversationCreate, Message, MessageCreate, RoleEnum
from ..models.user import User
from ..services.conversation_service import (
    create_conversation, get_conversations_by_user, get_conversation_by_id, 
    delete_conversation, add_message_to_conversation, get_messages_by_conversation,
    update_conversation_title
)
from .auth_router import get_current_user
from datetime import datetime
import json
from ..utils.ai_agent import todo_agent


chat_router = APIRouter()


@chat_router.post("/new", response_model=Dict[str, Any])
def create_new_conversation(
    conversation_data: ConversationCreate,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Create a new conversation for the current user.
    """
    try:
        conversation = create_conversation(
            db_session=db_session,
            conversation_create=conversation_data,
            user_id=current_user.id
        )
        
        return {
            "success": True,
            "data": {
                "conversation": conversation
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating conversation: {str(e)}"
        )


@chat_router.get("/conversations", response_model=Dict[str, Any])
def get_user_conversations(
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Get all conversations for the current user.
    """
    try:
        conversations = get_conversations_by_user(
            db_session=db_session,
            user_id=current_user.id
        )
        
        return {
            "success": True,
            "data": {
                "conversations": conversations
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving conversations: {str(e)}"
        )


@chat_router.get("/conversation/{conversation_id}", response_model=Dict[str, Any])
def get_conversation_messages(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Get all messages for a specific conversation.
    """
    try:
        messages = get_messages_by_conversation(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id
        )
        
        if not messages and get_conversation_by_id(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id
        ) is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access denied"
            )
        
        return {
            "success": True,
            "data": {
                "messages": messages
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving messages: {str(e)}"
        )


@chat_router.post("/conversation/{conversation_id}/message", response_model=Dict[str, Any])
def add_message_to_conversation_endpoint(
    conversation_id: int,
    message_data: MessageCreate,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Add a message to a specific conversation and get AI response.
    """
    try:
        # Verify the conversation belongs to the user
        conversation = get_conversation_by_id(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id
        )
        
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access denied"
            )
        
        # Add the user's message to the conversation
        user_message = add_message_to_conversation(
            db_session=db_session,
            conversation_id=conversation_id,
            message_create=message_data
        )
        
        # Process the user's message with the AI agent
        ai_response = todo_agent.process_message(
            user_message=message_data.content,
            user_id=current_user.id,
            conversation_id=conversation_id
        )
        
        # Create a message for the AI's response
        ai_message_data = MessageCreate(
            role=RoleEnum.assistant,
            content=ai_response["response"]
        )
        
        ai_message = add_message_to_conversation(
            db_session=db_session,
            conversation_id=conversation_id,
            message_create=ai_message_data
        )
        
        return {
            "success": True,
            "data": {
                "user_message": user_message,
                "ai_response": ai_message,
                "tool_calls_executed": ai_response.get("tool_calls_executed", 0)
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing message: {str(e)}"
        )


@chat_router.delete("/conversation/{conversation_id}", response_model=Dict[str, Any])
def delete_user_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Delete a specific conversation belonging to the current user.
    """
    try:
        success = delete_conversation(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access denied"
            )
        
        return {
            "success": True,
            "data": {
                "message": "Conversation deleted successfully"
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting conversation: {str(e)}"
        )


@chat_router.put("/conversation/{conversation_id}/title", response_model=Dict[str, Any])
def update_conversation_title_endpoint(
    conversation_id: int,
    title: Dict[str, str],  # Expecting {"title": "new title"}
    current_user: User = Depends(get_current_user),
    db_session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Update the title of a specific conversation.
    """
    try:
        new_title = title.get("title")
        if not new_title:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Title is required"
            )
        
        # Verify the conversation belongs to the user
        conversation = get_conversation_by_id(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id
        )
        
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access denied"
            )
        
        updated_conversation = update_conversation_title(
            db_session=db_session,
            conversation_id=conversation_id,
            user_id=current_user.id,
            new_title=new_title
        )
        
        if not updated_conversation:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update conversation title"
            )
        
        return {
            "success": True,
            "data": {
                "conversation": updated_conversation
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating conversation title: {str(e)}"
        )