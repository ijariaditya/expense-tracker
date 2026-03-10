from sqlalchemy.orm import Session
from app.models.expense_model import Expense
from app.schemas.expense_schema import ExpenseCreate
from app.utils.alert_manager import check_budget_alert

# record expenses
def record_expense(db: Session, expense_data: ExpenseCreate,user_id:int):
    expense_entry = Expense(
        amount=expense_data.amount,
        category=expense_data.category,
        description=expense_data.description,
        expense_date=expense_data.expense_date,
        user_id=user_id
    )

    db.add(expense_entry)
    db.commit()
    db.refresh(expense_entry)

    alert = check_budget_alert(
        db,
        user_id,
        expense_data.category,
        expense_data.expense_date
    )

    if alert:
        print(alert)

    return expense_entry

# get all expenses
def fetch_all_expenses(db: Session):
    
    return db.query(Expense).all()