from sqlmodel import Session, select
from typing import List, Optional
from ..models.conversation import Conversation, ConversationCreate, Message, MessageCreate, RoleEnum
from ..models.user import User
from datetime import datetime


def create_conversation(*, db_session: Session, conversation_create: ConversationCreate, user_id: int) -> Conversation:
    """Create a new conversation for a user."""
    conversation = Conversation.from_orm(conversation_create)
    conversation.user_id = user_id
    
    db_session.add(conversation)
    db_session.commit()
    db_session.refresh(conversation)
    
    return conversation


def get_conversations_by_user(*, db_session: Session, user_id: int) -> List[Conversation]:
    """Get all conversations for a specific user."""
    conversations = db_session.exec(
        select(Conversation).where(Conversation.user_id == user_id)
    ).all()
    
    return conversations


def get_conversation_by_id(*, db_session: Session, conversation_id: int, user_id: int) -> Optional[Conversation]:
    """Get a specific conversation by ID, ensuring it belongs to the user."""
    conversation = db_session.get(Conversation, conversation_id)
    
    if conversation and conversation.user_id == user_id:
        return conversation
    
    return None


def delete_conversation(*, db_session: Session, conversation_id: int, user_id: int) -> bool:
    """Delete a conversation, ensuring it belongs to the user."""
    conversation = db_session.get(Conversation, conversation_id)
    
    if conversation and conversation.user_id == user_id:
        db_session.delete(conversation)
        db_session.commit()
        return True
    
    return False


def add_message_to_conversation(*, db_session: Session, conversation_id: int, message_create: MessageCreate) -> Message:
    """Add a message to a conversation."""
    message = Message.from_orm(message_create)
    message.conversation_id = conversation_id
    
    db_session.add(message)
    db_session.commit()
    db_session.refresh(message)
    
    return message


def get_messages_by_conversation(*, db_session: Session, conversation_id: int, user_id: int) -> List[Message]:
    """Get all messages for a specific conversation, ensuring the conversation belongs to the user."""
    # First verify the conversation belongs to the user
    conversation = db_session.get(Conversation, conversation_id)
    
    if not conversation or conversation.user_id != user_id:
        return []
    
    messages = db_session.exec(
        select(Message).where(Message.conversation_id == conversation_id)
        .order_by(Message.timestamp)
    ).all()
    
    return messages


def update_conversation_title(*, db_session: Session, conversation_id: int, user_id: int, new_title: str) -> Optional[Conversation]:
    """Update the title of a conversation, ensuring it belongs to the user."""
    conversation = db_session.get(Conversation, conversation_id)
    
    if conversation and conversation.user_id == user_id:
        conversation.title = new_title
        conversation.updated_at = datetime.utcnow()
        
        db_session.add(conversation)
        db_session.commit()
        db_session.refresh(conversation)
        
        return conversation
    
    return None