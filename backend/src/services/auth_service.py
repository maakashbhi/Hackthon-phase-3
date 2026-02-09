from sqlmodel import Session, select
from fastapi import HTTPException, status
from typing import Optional
from ..models.user import User, UserCreate
from ..utils.password_utils import verify_password, get_password_hash
from ..utils.jwt_utils import create_access_token


class AuthService:
    def __init__(self):
        pass

    def register_user(self, user_data: UserCreate, db_session: Session) -> User:
        """
        Register a new user with email and password.
        
        Args:
            user_data: User creation data containing email and password
            db_session: Database session
            
        Returns:
            The created User object
            
        Raises:
            HTTPException: If email already exists
        """
        # Check if user with email already exists
        existing_user = db_session.exec(select(User).where(User.email == user_data.email)).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Hash the password
        hashed_password = get_password_hash(user_data.password)
        
        # Create new user
        db_user = User(email=user_data.email, hashed_password=hashed_password)
        db_session.add(db_user)
        db_session.commit()
        db_session.refresh(db_user)
        
        return db_user

    def authenticate_user(self, email: str, password: str, db_session: Session) -> Optional[User]:
        """
        Authenticate a user with email and password.
        
        Args:
            email: User's email
            password: User's password
            db_session: Database session
            
        Returns:
            The authenticated User object if credentials are valid, None otherwise
        """
        user = db_session.exec(select(User).where(User.email == email)).first()
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

    def create_token(self, user_id: int) -> str:
        """
        Create an access token for the given user.
        
        Args:
            user_id: The ID of the user
            
        Returns:
            The JWT access token
        """
        data = {"sub": str(user_id)}
        return create_access_token(data=data)