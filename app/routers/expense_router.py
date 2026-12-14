
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth_dependencies import get_current_user
from app.services.expense_service import expense_service
from app.schemas.expense_schema import ExpenseCreate, ExpenseUpdate, ExpenseResponse


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


# Add expense
@router.post("/", response_model=ExpenseResponse)
def create_expense(
    expense_data: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    owner_id = current_user

    return expense_service.create_expense(
        db=db,
        owner_id=owner_id,
        expense_data=expense_data
    )


# Get expenses for a building and selected month/year
@router.get("/building/{building_id}")
def get_building_expenses(
    building_id: int,
    month: int | None = Query(None, ge=1, le=12),
    year: int | None = Query(None, ge=2000, le=2100),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    owner_id = current_user

    return expense_service.get_building_expenses(
        db=db,
        owner_id=owner_id,
        building_id=building_id,
        month=month,
        year=year
    )


# Update expense
@router.put("/{expense_id}", response_model=ExpenseResponse)
def update_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    owner_id = current_user

    return expense_service.update_expense(
        db=db,
        owner_id=owner_id,
        expense_id=expense_id,
        expense_data=expense_data
    )


# Delete expense
@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    owner_id = current_user

    return expense_service.delete_expense(
        db=db,
        owner_id=owner_id,
        expense_id=expense_id
    )
