"""Record Controller - HTTP endpoints for Record operations"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schemas import RecordCreate, RecordResponse, RecordUpdate
from app.services.record_service import RecordService

router = APIRouter(prefix="/records", tags=["records"])


@router.post("/", response_model=RecordResponse, status_code=status.HTTP_201_CREATED)
def create_record(record_data: RecordCreate, db: Session = Depends(get_db)):
    """Create a new financial record"""
    try:
        return RecordService.create_record(db, record_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"error": str(e)})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={"error": str(e)})


@router.get("/", response_model=list[RecordResponse])
def get_records(
    type: str = None,
    category_id: int = None,
    user_id: int = None,
    db: Session = Depends(get_db)
):
    """Get all records with optional filters"""
    try:
        if type or category_id or user_id:
            return RecordService.get_filtered_records(db, type, category_id, user_id)
        return RecordService.get_all_records(db)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/{record_id}", response_model=RecordResponse)
def get_record(record_id: int, db: Session = Depends(get_db)):
    """Get record by ID"""
    try:
        return RecordService.get_record_by_id(db, record_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.put("/{record_id}", response_model=RecordResponse)
def update_record(record_id: int, record_data: RecordUpdate, db: Session = Depends(get_db)):
    """Update a financial record"""
    try:
        return RecordService.update_record(db, record_id, record_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"error": str(e)})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={"error": str(e)})


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record(record_id: int, db: Session = Depends(get_db)):
    """Delete a financial record (Admin only)"""
    try:
        RecordService.delete_record(db, record_id)
        return None
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": str(e)})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={"error": str(e)})
