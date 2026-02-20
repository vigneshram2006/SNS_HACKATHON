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

class InsightBase(BaseModel):
    month: str
    health_score: float
    ai_summary: str

class Insight(InsightBase):
    id: int
    owner_id: int
    
    class Config:
        orm_mode = True

class GoalBase(BaseModel):
    title: str
    target_amount: float
    current_amount: float = 0.0
    deadline: Optional[datetime] = None

class GoalCreate(GoalBase):
    pass

class Goal(GoalBase):
    id: int
    owner_id: int
    
    class Config:
        orm_mode = True

class BudgetBase(BaseModel):
    category: str
    limit_amount: float
    month: str

class BudgetCreate(BudgetBase):
    pass

class Budget(BudgetBase):
    id: int
    owner_id: int
    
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
    insights: List[Insight] = []
    goals: List[Goal] = []
    budgets: List[Budget] = []
    
    class Config:
        orm_mode = True
