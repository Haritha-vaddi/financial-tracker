from sqlalchemy import Column, Float, Date, ForeignKey, Integer, String
from app.database import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))
    amount = Column(Float, nullable=False)
    type = Column(String(10), nullable=False)  # income / expense
    date = Column(Date)
    notes = Column(String(255))