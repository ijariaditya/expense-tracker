from sqlalchemy.orm import Session
from app.models.budget_model import Budget
from app.schemas.budget_schema import BudgetCreate

def create_budget(db: Session, budget_data: BudgetCreate,user_id:int):
   
    budget_entry = Budget(
        category=budget_data.category,
        month=budget_data.month,
        budget_limit=budget_data.budget_limit,
        alert_threshold=budget_data.alert_threshold,
        user_id=user_id
    )

    db.add(budget_entry)
    db.commit()
    db.refresh(budget_entry)

    return budget_entry

def get_budgets(db: Session):
   

    return db.query(Budget).all()