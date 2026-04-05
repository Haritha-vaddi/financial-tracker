"""Record Service - Business logic for Record operations"""

from sqlalchemy.orm import Session
from app.repositories.record_repository import RecordRepository
from app.services.user_service import UserService
from app.services.category_service import CategoryService
from app.models.schemas import RecordCreate, RecordUpdate
from typing import List


class RecordService:
    """Service layer for record business logic"""

    @staticmethod
    def create_record(db: Session, record_data: RecordCreate):
        """Create a new record with validation"""
        # Validate user exists
        if not UserService.validate_user_exists(db, record_data.user_id):
            raise ValueError(f"User with ID {record_data.user_id} not found")

        # Validate category exists
        if not CategoryService.validate_category_exists(db, record_data.category_id):
            raise ValueError(f"Category with ID {record_data.category_id} not found")

        return RecordRepository.create_record(
            db,
            user_id=record_data.user_id,
            category_id=record_data.category_id,
            amount=record_data.amount,
            type=record_data.type,
            date=record_data.date,
            notes=record_data.notes
        )

    @staticmethod
    def get_all_records(db: Session):
        """Get all records"""
        return RecordRepository.get_all_records(db)

    @staticmethod
    def get_record_by_id(db: Session, record_id: int):
        """Get record by ID with validation"""
        record = RecordRepository.get_record_by_id(db, record_id)
        if not record:
            raise ValueError(f"Record with ID {record_id} not found")
        return record

    @staticmethod
    def get_filtered_records(db: Session, type: str = None, 
                           category_id: int = None, user_id: int = None):
        """Get filtered records"""
        return RecordRepository.get_records_filtered(db, type, category_id, user_id)

    @staticmethod
    def update_record(db: Session, record_id: int, record_data: RecordUpdate):
        """Update a record with validation"""
        record = RecordRepository.get_record_by_id(db, record_id)
        if not record:
            raise ValueError(f"Record with ID {record_id} not found")

        # Validate user if updating
        if record_data.user_id and not UserService.validate_user_exists(db, record_data.user_id):
            raise ValueError(f"User with ID {record_data.user_id} not found")

        # Validate category if updating
        if record_data.category_id and not CategoryService.validate_category_exists(db, record_data.category_id):
            raise ValueError(f"Category with ID {record_data.category_id} not found")

        # Build update dictionary
        update_data = {}
        if record_data.user_id is not None:
            update_data['user_id'] = record_data.user_id
        if record_data.category_id is not None:
            update_data['category_id'] = record_data.category_id
        if record_data.amount is not None:
            update_data['amount'] = record_data.amount
        if record_data.type is not None:
            update_data['type'] = record_data.type
        if record_data.date is not None:
            update_data['date'] = record_data.date
        if record_data.notes is not None:
            update_data['notes'] = record_data.notes

        return RecordRepository.update_record(db, record_id, **update_data)

    @staticmethod
    def delete_record(db: Session, record_id: int):
        """Delete a record with validation"""
        record = RecordRepository.get_record_by_id(db, record_id)
        if not record:
            raise ValueError(f"Record with ID {record_id} not found")
        
        return RecordRepository.delete_record(db, record_id)


