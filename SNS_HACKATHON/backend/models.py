from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    transactions = relationship("Transaction", back_populates="owner")
    reports = relationship("Report", back_populates="owner")
    receivables = relationship("Receivable", back_populates="owner")

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    category = Column(String)
    description = Column(String)
    type = Column(String) # 'income' or 'expense'
    date = Column(DateTime, default=datetime.utcnow)
    
    owner = relationship("User", back_populates="transactions")

class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    month = Column(String) # YYYY-MM
    health_score = Column(Float)
    ai_summary = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="reports")

class Receivable(Base):
    __tablename__ = "receivables"
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    client_name = Column(String)
    amount = Column(Float)
    due_date = Column(DateTime)
    status = Column(String, default="Unpaid") # Unpaid, Paid, Overdue
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="receivables")
