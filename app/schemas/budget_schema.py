from pydantic import BaseModel,Field


class BudgetCreate(BaseModel):
    category: str = Field(min_length=2, max_length=50)
    month: str
    budget_limit: float = Field(gt=0)
    alert_threshold: int = Field(gt=0, le=100)


class BudgetResponse(BaseModel):
    id: int
    category: str
    month: str
    budget_limit: float
    alert_threshold: float

    class Config:
        from_attributes = True