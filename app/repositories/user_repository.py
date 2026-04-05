"""User Repository - Data access layer for User operations"""

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.models.user import User
from typing import List, Optional


class UserRepository:
    """Repository for user database operations"""

    @staticmethod
    def create_user(db: Session, name: str, role: str) -> User:
        """Create a new user"""
        try:
            user = User(name=name, role=role)
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError as e:
            db.rollback()
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                raise ValueError("User with this name already exists")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_all_users(db: Session) -> List[User]:
        """Get all users"""
        try:
            return db.query(User).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        """Get user by ID"""
        try:
            return db.query(User).filter(User.id == user_id).first()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def update_user(db: Session, user_id: int, name: str = None, role: str = None) -> Optional[User]:
        """Update user details"""
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if user:
                if name:
                    user.name = name
                if role:
                    user.role = role
                db.commit()
                db.refresh(user)
            return user
        except IntegrityError as e:
            db.rollback()
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                raise ValueError("User with this name already exists")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        """Delete a user"""
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if user:
                db.delete(user)
                db.commit()
                return True
            return False
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

        return False
