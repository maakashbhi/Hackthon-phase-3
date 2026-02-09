import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from datetime import datetime
from unittest.mock import patch
from backend.src.main import create_app
from backend.src.models import User, Todo, Conversation, Message
from backend.src.models.user import UserCreate
from backend.src.models.todo import TodoCreate
from backend.src.models.conversation import ConversationCreate, MessageCreate, RoleEnum


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture():
    app = create_app()
    client = TestClient(app)
    return client


@pytest.fixture(name="sample_user")
def sample_user_fixture(session: Session):
    user = User(
        email="test@example.com",
        hashed_password="$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW"  # 'secret'
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_create_conversation(client: TestClient, session: Session, sample_user: User):
    # First, we need to authenticate to get a token
    # Since this is a test, we'll mock the authentication
    with patch('backend.src.api.auth_router.get_current_user', return_value=sample_user):
        response = client.post(
            "/chat/new",
            json={"title": "Test Conversation"},
            headers={"Authorization": "Bearer fake_token"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["conversation"]["title"] == "Test Conversation"
        assert data["data"]["conversation"]["user_id"] == sample_user.id


def test_get_conversations(client: TestClient, session: Session, sample_user: User):
    # Create a conversation first
    conversation = Conversation(
        title="Test Conversation",
        user_id=sample_user.id
    )
    session.add(conversation)
    session.commit()
    session.refresh(conversation)

    with patch('backend.src.api.auth_router.get_current_user', return_value=sample_user):
        response = client.get(
            "/chat/conversations",
            headers={"Authorization": "Bearer fake_token"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]["conversations"]) >= 1


def test_add_message_to_conversation(client: TestClient, session: Session, sample_user: User):
    # Create a conversation first
    conversation = Conversation(
        title="Test Conversation",
        user_id=sample_user.id
    )
    session.add(conversation)
    session.commit()
    session.refresh(conversation)

    with patch('backend.src.api.auth_router.get_current_user', return_value=sample_user):
        response = client.post(
            f"/chat/conversation/{conversation.id}/message",
            json={
                "role": "user",
                "content": "Test message"
            },
            headers={"Authorization": "Bearer fake_token"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["user_message"]["content"] == "Test message"
        assert data["data"]["ai_response"]["role"] == "assistant"