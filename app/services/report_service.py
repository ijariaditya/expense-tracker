from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.expense_model import Expense
from app.models.budget_model import Budget

# spending according to months
def monthly_spending(db: Session):
    results = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("total_spent")
        )
        .group_by(Expense.category)
        .all()
    )

    report = []

    for category, total in results:
        report.append({
            "category": category,
            "total_spent": total
        })

    return report

# budget comparison
def budget_comparison(db: Session):
    expenses = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("spent")
        )
        .group_by(Expense.category)
        .all()
    )

    report = []

    for category, spent in expenses:

        budget = db.query(Budget).filter(Budget.category == category).first()

        if budget:
            report.append({
                "category": category,
                "budget_limit": budget.budget_limit,
                "spent": spent,
                "remaining": budget.budget_limit - spent
            })

    return report