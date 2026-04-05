"""Category Service - Business logic for Category operations"""

from sqlalchemy.orm import Session
from app.repositories.category_repository import CategoryRepository
from app.models.schemas import CategoryCreate, CategoryUpdate
from typing import List, Optional


class CategoryService:
    """Service layer for category business logic"""

    @staticmethod
    def create_category(db: Session, category_data: CategoryCreate):
        """Create a new category with validation"""
        return CategoryRepository.create_category(db, category_data.name)

    @staticmethod
    def get_all_categories(db: Session):
        """Get all categories"""
        return CategoryRepository.get_all_categories(db)

    @staticmethod
    def get_category_by_id(db: Session, category_id: int):
        """Get category by ID with validation"""
        category = CategoryRepository.get_category_by_id(db, category_id)
        if not category:
            raise ValueError(f"Category with ID {category_id} not found")
        return category

    @staticmethod
    def update_category(db: Session, category_id: int, category_data: CategoryUpdate):
        """Update category details with validation"""
        category = CategoryRepository.get_category_by_id(db, category_id)
        if not category:
            raise ValueError(f"Category with ID {category_id} not found")
        
        # Only update if new name is provided
        if category_data.name:
            return CategoryRepository.update_category(db, category_id, category_data.name)
        return category

    @staticmethod
    def delete_category(db: Session, category_id: int):
        """Delete a category with validation"""
        category = CategoryRepository.get_category_by_id(db, category_id)
        if not category:
            raise ValueError(f"Category with ID {category_id} not found")
        
        return CategoryRepository.delete_category(db, category_id)

    @staticmethod
    def validate_category_exists(db: Session, category_id: int) -> bool:
        """Check if category exists"""
        category = CategoryRepository.get_category_by_id(db, category_id)
        return category is not None
