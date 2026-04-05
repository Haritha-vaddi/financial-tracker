"""User Repository - Data access layer for User operations"""

from sqlalchemy.orm import Session
from app.models.user import User
from typing import List, Optional


class UserRepository:
    """Repository for user database operations"""

    @staticmethod
    def create_user(db: Session, name: str, role: str) -> User:
        """Create a new user"""
        user = User(name=name, role=role)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def get_all_users(db: Session) -> List[User]:
        """Get all users"""
        return db.query(User).all()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update_user(db: Session, user_id: int, name: str = None, role: str = None) -> Optional[User]:
        """Update user details"""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            if name:
                user.name = name
            if role:
                user.role = role
            db.commit()
            db.refresh(user)
        return user

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        """Delete a user"""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            db.delete(user)
            db.commit()
            return True
        return False
