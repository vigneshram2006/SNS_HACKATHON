from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TransactionBase(BaseModel):
    amount: float
    category: str
    description: str
    type: str # "income" or "expense"
    date: Optional[datetime] = None

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    owner_id: int
    
    class Config:
        orm_mode = True

class ReportBase(BaseModel):
    month: str
    health_score: float
    ai_summary: str

class Report(ReportBase):
    id: int
    owner_id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class ReceivableBase(BaseModel):
    client_name: str
    amount: float
    due_date: datetime
    status: str = "Unpaid"

class Receivable(ReceivableBase):
    id: int
    owner_id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: str
    name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    transactions: List[Transaction] = []
    reports: List[Report] = []
    receivables: List[Receivable] = []
    
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str
