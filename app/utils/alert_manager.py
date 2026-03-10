from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.expense_model import Expense
from app.models.budget_model import Budget
from app.models.user_model import User
from app.utils.email_service import send_budget_alert_email

def check_budget_alert(db: Session, user_id: int, category: str, expense_date):
    # extracting month from the expense
    month = expense_date.strftime("%Y-%m")

    budget = db.query(Budget).filter(
        Budget.category == category,
        Budget.month == month,
        Budget.user_id == user_id
    ).first()

    # if no budget set, skip alert
    if not budget:
        return

    # calculate total spend of  a month
    total_spent = db.query(func.sum(Expense.amount)).filter(
        Expense.category == category,
        Expense.user_id == user_id
    ).scalar()

    if not total_spent:
        total_spent = 0

    user = db.query(User).filter(User.id == user_id).first()

    threshold_amount = budget.budget_limit * (budget.alert_threshold / 100)

    # send alert if budget exceeds
    if total_spent >= budget.budget_limit:

        message = "Your budget limit has been exceeded."

        send_budget_alert_email(user.email, user.name, category, message)

    # send alert if it has crossed threshold limit
    elif total_spent >= threshold_amount:

        message = "Your spending has reached the alert threshold."

        send_budget_alert_email(user.email, user.name, category, message)