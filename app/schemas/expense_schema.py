from pydantic import BaseModel,Field
from datetime import date



class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=2, max_length=50)
    description: str | None = None
    expense_date: date



class ExpenseResponse(BaseModel):
    id: int
    amount: float
    category: str
    description: str | None
    expense_date: date

    class Config:
        from_attributes = True