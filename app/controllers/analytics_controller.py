"""Analytics Controller - HTTP endpoints for Summary and Analytics operations"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.schemas import SummaryResponse
from app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/summary", tags=["analytics"])


@router.get("/", response_model=SummaryResponse)
def get_summary(db: Session = Depends(get_db)):
    """Get overall financial summary (total income, expense, balance)"""
    try:
        return AnalyticsService.get_summary(db)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/category", response_model=dict)
def get_category_summary(db: Session = Depends(get_db)):
    """Get category-wise summary"""
    try:
        summary = AnalyticsService.get_category_wise_summary(db)
        return summary
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/monthly", response_model=list[dict])
def get_monthly_summary(db: Session = Depends(get_db)):
    """Get monthly financial summary"""
    try:
        return AnalyticsService.get_monthly_summary(db)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
