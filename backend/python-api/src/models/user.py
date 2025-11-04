from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)

    expenses = relationship("Expense", back_populates="owner")
    categories = relationship("Category", back_populates="owner")
    goals = relationship("FinancialGoal", back_populates="owner")
    spending_plans = relationship("SpendingPlan", back_populates="owner")