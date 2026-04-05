"""Analytics Service - Business logic for financial summaries"""

from sqlalchemy.orm import Session
from app.repositories.record_repository import RecordRepository


class AnalyticsService:
    """Service layer for analytics and summary operations"""

    @staticmethod
    def get_summary(db: Session):
        """Get overall financial summary"""
        total_income = RecordRepository.get_total_income(db)
        total_expense = RecordRepository.get_total_expense(db)
        balance = total_income - total_expense

        return {
            'total_income': total_income,
            'total_expense': total_expense,
            'balance': balance
        }

    @staticmethod
    def get_category_wise_summary(db: Session):
        """Get category-wise financial summary"""
        return RecordRepository.get_category_wise_summary(db)

    @staticmethod
    def get_monthly_summary(db: Session):
        """Get monthly financial summary"""
        return RecordRepository.get_monthly_summary(db)
