"""Category Repository - Data access layer for Category operations"""

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.models.category import Category
from typing import List, Optional


class CategoryRepository:
    """Repository for category database operations"""

    @staticmethod
    def create_category(db: Session, name: str) -> Category:
        """Create a new category"""
        try:
            category = Category(name=name)
            db.add(category)
            db.commit()
            db.refresh(category)
            return category
        except IntegrityError as e:
            db.rollback()
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                raise ValueError("Category with this name already exists")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_all_categories(db: Session) -> List[Category]:
        """Get all categories"""
        try:
            return db.query(Category).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
        """Get category by ID"""
        try:
            return db.query(Category).filter(Category.id == category_id).first()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def update_category(db: Session, category_id: int, name: str) -> Optional[Category]:
        """Update category details"""
        try:
            category = db.query(Category).filter(Category.id == category_id).first()
            if category:
                category.name = name
                db.commit()
                db.refresh(category)
            return category
        except IntegrityError as e:
            db.rollback()
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                raise ValueError("Category with this name already exists")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def delete_category(db: Session, category_id: int) -> bool:
        """Delete a category"""
        try:
            category = db.query(Category).filter(Category.id == category_id).first()
            if category:
                db.delete(category)
                db.commit()
                return True
            return False
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

