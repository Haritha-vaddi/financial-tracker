"""Record Repository - Data access layer for Record operations"""

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.models.records import Record
from app.models.category import Category
from datetime import date
from typing import List, Optional


class RecordRepository:
    """Repository for record database operations"""

    @staticmethod
    def create_record(db: Session, user_id: int, category_id: int, 
                     amount: float, type: str, date: date, notes: str = None) -> Record:
        """Create a new record"""
        try:
            record = Record(
                user_id=user_id,
                category_id=category_id,
                amount=amount,
                type=type,
                date=date,
                notes=notes
            )
            db.add(record)
            db.commit()
            db.refresh(record)
            return record
        except IntegrityError as e:
            db.rollback()
            if "foreign key" in str(e).lower():
                raise ValueError("Invalid user or category ID")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_all_records(db: Session) -> List[Record]:
        """Get all records"""
        try:
            return db.query(Record).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_record_by_id(db: Session, record_id: int) -> Optional[Record]:
        """Get record by ID"""
        try:
            return db.query(Record).filter(Record.id == record_id).first()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_records_by_type(db: Session, type: str) -> List[Record]:
        """Get records filtered by type"""
        try:
            return db.query(Record).filter(Record.type == type.lower()).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_records_by_category(db: Session, category_id: int) -> List[Record]:
        """Get records filtered by category"""
        try:
            return db.query(Record).filter(Record.category_id == category_id).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_records_by_user(db: Session, user_id: int) -> List[Record]:
        """Get records filtered by user"""
        try:
            return db.query(Record).filter(Record.user_id == user_id).all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_records_filtered(db: Session, type: str = None, 
                           category_id: int = None, user_id: int = None) -> List[Record]:
        """Get records with multiple filters"""
        try:
            query = db.query(Record)
            if type:
                query = query.filter(Record.type == type.lower())
            if category_id:
                query = query.filter(Record.category_id == category_id)
            if user_id:
                query = query.filter(Record.user_id == user_id)
            return query.all()
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def update_record(db: Session, record_id: int, **kwargs) -> Optional[Record]:
        """Update record details"""
        try:
            record = db.query(Record).filter(Record.id == record_id).first()
            if record:
                for key, value in kwargs.items():
                    if value is not None and hasattr(record, key):
                        setattr(record, key, value)
                db.commit()
                db.refresh(record)
            return record
        except IntegrityError as e:
            db.rollback()
            if "foreign key" in str(e).lower():
                raise ValueError("Invalid user or category ID")
            raise ValueError("Database integrity error occurred")
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def delete_record(db: Session, record_id: int) -> bool:
        """Delete a record"""
        try:
            record = db.query(Record).filter(Record.id == record_id).first()
            if record:
                db.delete(record)
                db.commit()
                return True
            return False
        except SQLAlchemyError as e:
            db.rollback()
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_total_income(db: Session) -> float:
        """Get total income"""
        try:
            result = db.query(Record).filter(Record.type == 'income').all()
            return sum(r.amount for r in result) if result else 0.0
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_total_expense(db: Session) -> float:
        """Get total expense"""
        try:
            result = db.query(Record).filter(Record.type == 'expense').all()
            return sum(r.amount for r in result) if result else 0.0
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")


    @staticmethod
    def get_category_wise_summary(db: Session) -> dict:
        """Get category-wise summary"""
        try:
            records = db.query(Record).all()
            categories = db.query(Category).all()
            
            summary = {}
            for category in categories:
                total = sum(r.amount for r in records if r.category_id == category.id)
                if total > 0:
                    summary[category.name] = total
            
            return summary
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

    @staticmethod
    def get_monthly_summary(db: Session) -> List[dict]:
        """Get monthly summary"""
        try:
            records = db.query(Record).all()
            monthly_data = {}
            
            for record in records:
                month_key = record.date.strftime('%Y-%m')
                if month_key not in monthly_data:
                    monthly_data[month_key] = {'income': 0, 'expense': 0}
                
                if record.type == 'income':
                    monthly_data[month_key]['income'] += record.amount
                else:
                    monthly_data[month_key]['expense'] += record.amount
            
            result = []
            for month, amounts in sorted(monthly_data.items()):
                result.append({
                    'month': month,
                    'income': amounts['income'],
                    'expense': amounts['expense'],
                    'balance': amounts['income'] - amounts['expense']
                })
            
            return result
        except SQLAlchemyError as e:
            raise ValueError(f"Database error: {str(e)}")

