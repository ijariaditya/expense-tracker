from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.services.report_service import monthly_spending, budget_comparison
from app.utils.jwt_handler import get_current_user
from app.models.user_model import User
from app.models.expense_model import Expense
from app.models.budget_model import Budget

router = APIRouter(prefix="/reports", tags=["Reports"])

# Report routes for monthly and for comparison
@router.get("/monthly")
def get_monthly_report(
    month: str,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    expenses = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("total_spent")
        )
        .filter(
            Expense.user_id == user.id,
            func.strftime("%Y-%m", Expense.expense_date) == month
        )
        .group_by(Expense.category)
        .all()
    )

    return [
        {
            "category": e.category,
            "total_spent": e.total_spent
        }
        for e in expenses
    ]


@router.get("/budget-comparison")
def get_budget_comparison(
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    budgets = db.query(Budget).filter(Budget.user_id == user.id).all()

    result = []

    for budget in budgets:

        total_spent = (
            db.query(func.sum(Expense.amount))
            .filter(
                Expense.category == budget.category,
                Expense.user_id == user.id
            )
            .scalar()
        ) or 0

        result.append({
            "category": budget.category,
            "budget_limit": budget.budget_limit,
            "spent": total_spent
        })

    return result