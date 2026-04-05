"""Record Repository - Data access layer for Record operations"""

from sqlalchemy.orm import Session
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

    @staticmethod
    def get_all_records(db: Session) -> List[Record]:
        """Get all records"""
        return db.query(Record).all()

    @staticmethod
    def get_record_by_id(db: Session, record_id: int) -> Optional[Record]:
        """Get record by ID"""
        return db.query(Record).filter(Record.id == record_id).first()

    @staticmethod
    def get_records_by_type(db: Session, type: str) -> List[Record]:
        """Get records filtered by type"""
        return db.query(Record).filter(Record.type == type.lower()).all()

    @staticmethod
    def get_records_by_category(db: Session, category_id: int) -> List[Record]:
        """Get records filtered by category"""
        return db.query(Record).filter(Record.category_id == category_id).all()

    @staticmethod
    def get_records_by_user(db: Session, user_id: int) -> List[Record]:
        """Get records filtered by user"""
        return db.query(Record).filter(Record.user_id == user_id).all()

    @staticmethod
    def get_records_filtered(db: Session, type: str = None, 
                           category_id: int = None, user_id: int = None) -> List[Record]:
        """Get records with multiple filters"""
        query = db.query(Record)
        if type:
            query = query.filter(Record.type == type.lower())
        if category_id:
            query = query.filter(Record.category_id == category_id)
        if user_id:
            query = query.filter(Record.user_id == user_id)
        return query.all()

    @staticmethod
    def update_record(db: Session, record_id: int, **kwargs) -> Optional[Record]:
        """Update record details"""
        record = db.query(Record).filter(Record.id == record_id).first()
        if record:
            for key, value in kwargs.items():
                if value is not None and hasattr(record, key):
                    setattr(record, key, value)
            db.commit()
            db.refresh(record)
        return record

    @staticmethod
    def delete_record(db: Session, record_id: int) -> bool:
        """Delete a record"""
        record = db.query(Record).filter(Record.id == record_id).first()
        if record:
            db.delete(record)
            db.commit()
            return True
        return False

    @staticmethod
    def get_total_income(db: Session) -> float:
        """Get total income"""
        result = db.query(Record).filter(Record.type == 'income').all()
        return sum(r.amount for r in result) if result else 0.0

    @staticmethod
    def get_total_expense(db: Session) -> float:
        """Get total expense"""
        result = db.query(Record).filter(Record.type == 'expense').all()
        return sum(r.amount for r in result) if result else 0.0

    @staticmethod
    def get_category_wise_summary(db: Session) -> dict:
        """Get category-wise summary"""
        records = db.query(Record).all()
        categories = db.query(Category).all()
        
        summary = {}
        for category in categories:
            total = sum(r.amount for r in records if r.category_id == category.id)
            if total > 0:
                summary[category.name] = total
        
        return summary

    @staticmethod
    def get_monthly_summary(db: Session) -> List[dict]:
        """Get monthly summary"""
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
