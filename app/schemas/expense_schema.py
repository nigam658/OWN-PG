from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime


class ExpenseCreate(BaseModel):
    building_id: int
    reason: str = Field(..., min_length=1, max_length=500)
    amount: Decimal = Field(..., gt=0)


class ExpenseUpdate(BaseModel):
    reason: str = Field(..., min_length=1, max_length=500)
    amount: Decimal = Field(..., gt=0)


class ExpenseResponse(BaseModel):
    id: int
    owner_id: int
    building_id: int
    reason: str
    amount: Decimal
    expense_date: datetime

    class Config:
        from_attributes = True
