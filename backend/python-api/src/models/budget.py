from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class SpendingPlan(Base):
    __tablename__ = "spending_plans"

    id = Column(Integer, primary_key=True, index=True)
    month = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    allocated_amount = Column(Float, nullable=False)
    created_at = Column(Date, default=datetime.date.today)
    owner_id = Column(Integer, ForeignKey("users.id"))

    category = relationship("Category", back_populates="spending_plans")
    owner = relationship("User", back_populates="spending_plans")