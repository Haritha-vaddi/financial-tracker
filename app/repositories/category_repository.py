"""Category Repository - Data access layer for Category operations"""

from sqlalchemy.orm import Session
from app.models.category import Category
from typing import List, Optional


class CategoryRepository:
    """Repository for category database operations"""

    @staticmethod
    def create_category(db: Session, name: str) -> Category:
        """Create a new category"""
        category = Category(name=name)
        db.add(category)
        db.commit()
        db.refresh(category)
        return category

    @staticmethod
    def get_all_categories(db: Session) -> List[Category]:
        """Get all categories"""
        return db.query(Category).all()

    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
        """Get category by ID"""
        return db.query(Category).filter(Category.id == category_id).first()

    @staticmethod
    def update_category(db: Session, category_id: int, name: str) -> Optional[Category]:
        """Update category details"""
        category = db.query(Category).filter(Category.id == category_id).first()
        if category:
            category.name = name
            db.commit()
            db.refresh(category)
        return category

    @staticmethod
    def delete_category(db: Session, category_id: int) -> bool:
        """Delete a category"""
        category = db.query(Category).filter(Category.id == category_id).first()
        if category:
            db.delete(category)
            db.commit()
            return True
        return False
