
from datetime import datetime, date
from decimal import Decimal

from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.expense_model import Expense
from app.models.building_model import Building
from app.schemas.expense_schema import ExpenseCreate, ExpenseUpdate
from app.utils.time import now_ist


class ExpenseService:

    # Create a new expense
    def create_expense(
        self,
        db: Session,
        owner_id: int,
        expense_data: ExpenseCreate
    ):

        # Verify building belongs to logged-in owner
        building = (
            db.query(Building)
            .filter(
                Building.id == expense_data.building_id,
                Building.owner_id == owner_id
            )
            .first()
        )

        if not building:
            raise HTTPException(
                status_code=404,
                detail="Building not found"
            )

        expense = Expense(
            owner_id=owner_id,
            building_id=expense_data.building_id,
            reason=expense_data.reason.strip(),
            amount=expense_data.amount,
            expense_date=now_ist()
        )

        try:
            db.add(expense)
            db.commit()
            db.refresh(expense)

        except Exception:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail="Failed to create expense"
            )

        return expense

    # Get expenses for a building and selected month/year
    def get_building_expenses(
        self,
        db: Session,
        owner_id: int,
        building_id: int,
        month: int | None = None,
        year: int | None = None
    ):

        # Verify building ownership
        building = (
            db.query(Building)
            .filter(
                Building.id == building_id,
                Building.owner_id == owner_id
            )
            .first()
        )

        if not building:
            raise HTTPException(
                status_code=404,
                detail="Building not found"
            )

        if (month is None) != (year is None):
            raise HTTPException(
                status_code=400,
                detail="Both month and year must be provided"
            )

        today = now_ist().date()

        if month is None and year is None:
            month = today.month
            year = today.year

        if not 1 <= month <= 12 or year < 2000 or year > 2100:
            raise HTTPException(
                status_code=400,
                detail="Invalid month or year"
            )

        start_date = date(year, month, 1)

        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

        expenses = (
            db.query(Expense)
            .filter(
                Expense.owner_id == owner_id,
                Expense.building_id == building_id,
                Expense.expense_date >= start_date,
                Expense.expense_date < end_date
            )
            .order_by(Expense.expense_date.desc())
            .all()
        )

        total_expense = sum(
            (Decimal(str(item.amount)) for item in expenses),
            Decimal("0")
        )

        return {
            "building_id": building_id,
            "month": start_date.strftime("%Y-%m"),
            "total_expense": total_expense,
            "expense_count": len(expenses),
            "expenses": expenses
        }

    # Update an existing expense
    def update_expense(
        self,
        db: Session,
        owner_id: int,
        expense_id: int,
        expense_data: ExpenseUpdate
    ):

        expense = (
            db.query(Expense)
            .filter(
                Expense.id == expense_id,
                Expense.owner_id == owner_id
            )
            .first()
        )

        if not expense:
            raise HTTPException(
                status_code=404,
                detail="Expense not found"
            )

        expense.reason = expense_data.reason.strip()
        expense.amount = expense_data.amount

        try:
            db.commit()
            db.refresh(expense)

        except Exception:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail="Failed to update expense"
            )

        return expense

    # Delete an expense
    def delete_expense(
        self,
        db: Session,
        owner_id: int,
        expense_id: int
    ):

        expense = (
            db.query(Expense)
            .filter(
                Expense.id == expense_id,
                Expense.owner_id == owner_id
            )
            .first()
        )

        if not expense:
            raise HTTPException(
                status_code=404,
                detail="Expense not found"
            )

        try:
            db.delete(expense)
            db.commit()

        except Exception:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail="Failed to delete expense"
            )

        return {
            "success": True,
            "message": "Expense deleted successfully"
        }


expense_service = ExpenseService()
