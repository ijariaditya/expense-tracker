from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base


class Budget(Base):
    __tablename__ = "budgets"

    
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, nullable=False)
    month = Column(String, nullable=False)
    budget_limit = Column(Float, nullable=False)
    alert_threshold = Column(Float, default=90)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer)