from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from sqlmodel import Session
from typing import Dict, Any
from ..database import get_session
from ..models.user import User, UserCreate
from ..services.auth_service import AuthService
from ..utils.jwt_utils import verify_token
import json


auth_router = APIRouter()
auth_service = AuthService()


@auth_router.post("/signup")
def register(user_data: UserCreate, db_session: Session = Depends(get_session)) -> Dict[str, Any]:
    """
    Register a new user with email and password.
    """
    try:
        user = auth_service.register_user(user_data, db_session)
        return {
            "success": True,
            "data": {
                "message": "User registered successfully"
            }
        }
    except HTTPException as e:
        return {
            "success": False,
            "error": e.detail
        }


@auth_router.post("/login")
def login(response: Response, user_data: UserCreate, db_session: Session = Depends(get_session)) -> Dict[str, Any]:
    """
    Authenticate user with email and password, return JWT token.
    """
    user = auth_service.authenticate_user(user_data.email, user_data.password, db_session)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    # Create access token
    access_token = auth_service.create_token(user.id)
    
    # Set token in httpOnly cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",
        max_age=1800  # 30 minutes
    )
    
    return {
        "success": True,
        "data": {
            "access_token": access_token,
            "token_type": "bearer"
        }
    }


@auth_router.post("/logout")
def logout(response: Response) -> Dict[str, Any]:
    """
    Invalidate the current user session.
    """
    # Clear the access token cookie
    response.delete_cookie(key="access_token")
    
    return {
        "success": True,
        "data": {
            "message": "Logged out successfully"
        }
    }


def get_current_user(request: Request, db_session: Session = Depends(get_session)):
    """
    Get the current authenticated user based on the JWT token.
    """
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    try:
        payload = verify_token(token)
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
    except HTTPException:
        # Re-raise the HTTPException if it's already properly formatted
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Retrieve user from database
    user = db_session.get(User, int(user_id))
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user