"""User Service - Business logic for User operations"""

from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.models.schemas import UserCreate, UserUpdate
from typing import List, Optional


class UserService:
    """Service layer for user business logic"""

    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        """Create a new user with validation"""
        return UserRepository.create_user(db, user_data.name, user_data.role)

    @staticmethod
    def get_all_users(db: Session):
        """Get all users"""
        return UserRepository.get_all_users(db)

    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        """Get user by ID with validation"""
        user = UserRepository.get_user_by_id(db, user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        return user

    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdate):
        """Update user details with validation"""
        user = UserRepository.get_user_by_id(db, user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        return UserRepository.update_user(
            db, 
            user_id, 
            name=user_data.name,
            role=user_data.role
        )

    @staticmethod
    def delete_user(db: Session, user_id: int):
        """Delete a user with validation"""
        user = UserRepository.get_user_by_id(db, user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        return UserRepository.delete_user(db, user_id)

    @staticmethod
    def validate_user_exists(db: Session, user_id: int) -> bool:
        """Check if user exists"""
        user = UserRepository.get_user_by_id(db, user_id)
        return user is not None
