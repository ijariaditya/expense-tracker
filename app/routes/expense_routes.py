from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date 

from app.database import get_db
from app.schemas.expense_schema import ExpenseCreate, ExpenseResponse
from app.services.expense_service import record_expense,fetch_all_expenses
from app.utils.jwt_handler import get_current_user
from app.models.user_model import User
from app.models.expense_model import Expense

# EXPENSE routes which include GET,POST,PUT and DELETE

router = APIRouter(prefix="/expenses", tags=["Expenses"])

@router.post("/")
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    return record_expense(db, expense, user.id)

@router.get("/")
def get_expenses(
    category: str | None = None,
    start_date:date |None=None,
    end_date:date |None=None,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    query = db.query(Expense).filter(Expense.user_id == user.id)

    if category:
        query = query.filter(Expense.category == category)

    if start_date:
        query = query.filter(Expense.expense_date >= start_date)

    if end_date:
        query = query.filter(Expense.expense_date <= end_date)


    expenses = query.all()

    return expenses

@router.put("/{expense_id}")
def update_expense(
    expense_id: int,
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    db_expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == user.id
    ).first()

    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db_expense.amount = expense.amount
    db_expense.category = expense.category
    db_expense.description = expense.description
    db_expense.expense_date = expense.expense_date

    db.commit()
    db.refresh(db_expense)

    return db_expense

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    db_expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == user.id
    ).first()

    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(db_expense)
    db.commit()

    return {"message": "Expense deleted successfully"}