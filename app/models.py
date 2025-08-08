from sqlalchemy import Column, Integer, String, Date, JSON, DateTime, func
from .database import Base

class WheelSpecification(Base):
    __tablename__ = "wheel_specifications"
    id = Column(Integer, primary_key=True, index=True)
    form_number = Column(String, unique=True, index=True, nullable=False)
    submitted_by = Column(String, nullable=True)
    submitted_date = Column(Date, nullable=True)
    fields = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
