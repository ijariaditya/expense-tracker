from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.budget_schema import BudgetCreate, BudgetResponse
from app.services.budget_service import create_budget, get_budgets
from app.utils.jwt_handler import get_current_user
from app.models.user_model import User
from app.models.budget_model import Budget

router = APIRouter(prefix="/budgets", tags=["Budgets"])

# Budget routes include POST,GET,PUT  and  DELETE
@router.post("/")
def create_budget_route(
    budget: BudgetCreate,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    return create_budget(db, budget, user.id)


@router.get("/")
def list_budgets(
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    budgets = db.query(Budget).filter(Budget.user_id == user.id).all()

    return budgets


@router.put("/{budget_id}")
def update_budget(
    budget_id: int,
    budget: BudgetCreate,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    db_budget = db.query(Budget).filter(
        Budget.id == budget_id,
        Budget.user_id == user.id
    ).first()

    if not db_budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    db_budget.category = budget.category
    db_budget.month = budget.month
    db_budget.budget_limit = budget.budget_limit
    db_budget.alert_threshold = budget.alert_threshold

    db.commit()
    db.refresh(db_budget)

    return db_budget


@router.delete("/{budget_id}")
def delete_budget(
    budget_id: int,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user)
):

    user = db.query(User).filter(User.email == user_email).first()

    db_budget = db.query(Budget).filter(
        Budget.id == budget_id,
        Budget.user_id == user.id
    ).first()

    if not db_budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    db.delete(db_budget)
    db.commit()

    return {"message": "Budget deleted successfully"}