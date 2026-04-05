from pydantic import BaseModel, field_validator
from datetime import date
from typing import Optional

# ==================== USER SCHEMAS ====================

class UserCreate(BaseModel):
    name: str
    role: str

    @field_validator('name')
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Name cannot be empty')
        return v
    
    @field_validator('role')
    def role_valid(cls, v):
        valid_roles = ['admin', 'analyst', 'viewer']
        if v.lower() not in valid_roles:
            raise ValueError(f'Role must be one of {valid_roles}')
        return v.lower()


class UserResponse(BaseModel):
    id: int
    name: str
    role: str

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None

    @field_validator('name')
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Name cannot be empty')
        return v
    
    @field_validator('role')
    def role_valid(cls, v):
        valid_roles = ['admin', 'analyst', 'viewer']
        if v is not None and v.lower() not in valid_roles:
            raise ValueError(f'Role must be one of {valid_roles}')
        return v.lower() if v else v


# ==================== CATEGORY SCHEMAS ====================

class CategoryCreate(BaseModel):
    name: str

    @field_validator('name')
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Category name cannot be empty')
        return v


class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class CategoryUpdate(BaseModel):
    name: Optional[str] = None

    @field_validator('name')
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Category name cannot be empty')
        return v


# ==================== RECORD SCHEMAS ====================

class RecordCreate(BaseModel):
    user_id: int
    category_id: int
    amount: float
    type: str
    date: date
    notes: Optional[str] = None

    @field_validator('amount')
    def amount_positive(cls, v):
        if v <= 0:
            raise ValueError('Amount must be greater than 0')
        return v
    
    @field_validator('type')
    def type_valid(cls, v):
        valid_types = ['income', 'expense']
        if v.lower() not in valid_types:
            raise ValueError(f'Type must be one of {valid_types}')
        return v.lower()


class RecordUpdate(BaseModel):
    user_id: Optional[int] = None
    category_id: Optional[int] = None
    amount: Optional[float] = None
    type: Optional[str] = None
    date: Optional[date] = None
    notes: Optional[str] = None

    @field_validator('amount')
    def amount_positive(cls, v):
        if v is not None and v <= 0:
            raise ValueError('Amount must be greater than 0')
        return v
    
    @field_validator('type')
    def type_valid(cls, v):
        valid_types = ['income', 'expense']
        if v is not None and v.lower() not in valid_types:
            raise ValueError(f'Type must be one of {valid_types}')
        return v.lower() if v else v


class RecordResponse(BaseModel):
    id: int
    user_id: int
    category_id: int
    amount: float
    type: str
    date: date
    notes: Optional[str] = None

    class Config:
        from_attributes = True


# ==================== SUMMARY SCHEMAS ====================

class SummaryResponse(BaseModel):
    total_income: float
    total_expense: float
    balance: float


class CategorySummaryResponse(BaseModel):
    category: str
    total: float


class MonthlySummaryResponse(BaseModel):
    month: str
    income: float
    expense: float
    balance: float
