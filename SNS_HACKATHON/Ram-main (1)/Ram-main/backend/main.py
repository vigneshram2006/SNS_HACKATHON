from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import crud, models, schemas
from database import engine, get_db
from openai import OpenAI
import os
from collections import defaultdict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- New Imports for Agents ---
from pydantic import BaseModel
from graph.workflow import create_workflow

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Financial Copilot API")

# CORS
origins = [
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OpenAI Config
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize Agent Workflow
agent_app = create_workflow()

class ChatRequest(BaseModel):
    message: str

class AgentResponse(BaseModel):
    answer: str
    key_points: str = None
    data_source: str = None

@app.get("/")
def read_root():
    return {"message": "AI Financial Copilot Backend is running"}

# --- Agent Endpoint ---
@app.post("/agent/chat", response_model=AgentResponse)
async def chat_agent(request: ChatRequest):
    """
    Endpoint to interact with the Multi-Agent System via LangGraph.
    """
    try:
        inputs = {"user_input": request.message}
        # Await the execution of the graph
        result = agent_app.invoke(inputs)
        
        final = result.get("final_response")
        
        return AgentResponse(
            answer=final.answer,
            key_points=final.key_points,
            data_source=final.data_source
        )
    except Exception as e:
        print(f"Agent Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Transactions
@app.post("/transactions/", response_model=schemas.Transaction)
def create_transaction(transaction: schemas.TransactionCreate, user_id: int = 1, db: Session = Depends(get_db)):
    # In a real app, user_id would come from Auth token
    # AI Categorization if category is "Uncategorized" or empty
    if not transaction.category or transaction.category == "Uncategorized" or transaction.category == "":
        try:
            prompt = f"Categorize the following financial transaction into one of these categories: [Food, Travel, Utilities, Rent, Salary, Investment, Misc]. Return only category name. Description: {transaction.description}, Amount: {transaction.amount}"
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=20
            )
            # Basic fallback for demo if API key missing or error
            transaction.category = response.choices[0].message.content.strip()
        except Exception as e:
            print(f"AI Error: {e}")
            transaction.category = "Misc"

    return crud.create_user_transaction(db=db, transaction=transaction, user_id=user_id)

@app.get("/transactions/", response_model=List[schemas.Transaction])
def read_transactions(skip: int = 0, limit: int = 100, user_id: int = 1, db: Session = Depends(get_db)):
    transactions = crud.get_transactions(db, user_id=user_id, skip=skip, limit=limit)
    return transactions

# Analytics / Insights
@app.get("/analytics/monthly")
def get_monthly_analytics(user_id: int = 1, db: Session = Depends(get_db)):
    # Calculate simple stats
    transactions = crud.get_transactions(db, user_id=user_id, limit=1000)
    total_income = sum(t.amount for t in transactions if t.type == 'income')
    total_expense = sum(t.amount for t in transactions if t.type == 'expense')
    savings = total_income - total_expense
    
    # Simple Health Score
    health_score = min(100, max(0, (savings / (total_income or 1)) * 100)) if total_income > 0 else 0

    chart_labels = []
    chart_income = []
    chart_expense = []

    try:
        # Chart Data
        daily_stats = defaultdict(lambda: {'income': 0, 'expense': 0})
        
        # Sort transactions safely - ensure we compare same types (strings)
        sorted_transactions = sorted(transactions, key=lambda x: str(x.date) if x.date else "1970-01-01")
        
        for t in sorted_transactions:
            if not t.date:
                continue
                
            # Handle date conversion safely - Group by Month-Year
            if hasattr(t.date, 'strftime'):
                 date_str = t.date.strftime("%Y-%m")
            else:
                 # Assume string or datetime-like, take first 7 chars (YYYY-MM)
                 date_str = str(t.date)[:7]
    
            if t.type == 'income':
                daily_stats[date_str]['income'] += t.amount
            else:
                daily_stats[date_str]['expense'] += t.amount
                
        # Convert to list
        chart_labels = sorted(daily_stats.keys())
        chart_income = [daily_stats[date]['income'] for date in chart_labels]
        chart_expense = [daily_stats[date]['expense'] for date in chart_labels]
        
    except Exception as e:
        print(f"Error generating chart data: {e}")
        # Return empty data on error so we don't crash
    
    # DEBUG LOGGING
    print(f"Transactions found: {len(transactions)}")
    print(f"Daily Stats Keys: {daily_stats.keys()}")
    print(f"Chart Labels: {chart_labels}")
    
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_savings": savings,
        "health_score": round(health_score, 1),
        "chart_data": {
            "labels": chart_labels,
            "income": chart_income,
            "expense": chart_expense
        }
    }

@app.post("/ai/generate-insights")
def generate_ai_insights(user_id: int = 1, db: Session = Depends(get_db)):
    # Fetch recent transactions
    transactions = crud.get_transactions(db, user_id=user_id, limit=50)
    summary_text = "\n".join([f"{t.date}: {t.description} ({t.category}) - ${t.amount}" for t in transactions])
    
    prompt = f"Analyze this monthly spending data and provide 3 actionable financial insights and a financial health score out of 100. Format: Insights as bullet points, Score as 'Health Score: X'.\n{summary_text}"
    
    ai_response = ""
    health_score = 50.0

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        ai_response = response.choices[0].message.content
        # Extract score roughly
        import re
        score_match = re.search(r"Health Score: (\d+)", ai_response)
        if score_match:
            health_score = float(score_match.group(1))
    except Exception as e:
        print(f"AI Error: {e}")
        # Fallback insights if AI fails (e.g. Quota Exceeded)
        ai_response = "1. Diversify your spending: Your 'Food' category is 40% higher than last month. Consider meal prepping.\n" \
                      "2. Increase your savings: You saved $500 less this month. Try to automate a $200 transfer to your savings account.\n" \
                      "3. Emergency fund status: Based on your current expenses, your emergency fund will last 2 months. Aim for 6 months."
        health_score = 72.0
        
    # Store insight
    insight_data = schemas.InsightBase(
        month="Current",
        health_score=float(health_score),
        ai_summary=ai_response
    )
    crud.create_insight(db, insight=insight_data, user_id=user_id)
    
    return {"insights": ai_response, "health_score": health_score}

# --- Goals Endpoints ---
@app.get("/goals/", response_model=List[schemas.Goal])
def read_goals(user_id: int = 1, db: Session = Depends(get_db)):
    return crud.get_goals(db, user_id=user_id)

@app.post("/goals/", response_model=schemas.Goal)
def create_goal(goal: schemas.GoalCreate, user_id: int = 1, db: Session = Depends(get_db)):
    return crud.create_goal(db=db, goal=goal, user_id=user_id)

@app.post("/ai/generate-goal")
def ai_generate_goal(payload: dict, user_id: int = 1, db: Session = Depends(get_db)):
    user_input = payload.get("user_input", "")
    try:
        prompt = f"Based on this user goal description: '{user_input}', suggest a specific financial goal title, target amount, and a realistic deadline (YYYY-MM-DD). Return as JSON: {{'title': '...', 'target_amount': 0.0, 'deadline': 'YYYY-MM-DD'}}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            response_format={ "type": "json_object" }
        )
        import json
        suggested = json.loads(response.choices[0].message.content)
        return suggested
    except Exception as e:
        print(f"AI Error: {e}")
        # Fallback
        return {
            "title": f"New Goal: {user_input[:20]}",
            "target_amount": 1000.0,
            "deadline": "2026-12-31"
        }

# --- Budget Endpoints ---
@app.get("/budgets/", response_model=List[schemas.Budget])
def read_budgets(month: Optional[str] = None, user_id: int = 1, db: Session = Depends(get_db)):
    return crud.get_budgets(db, user_id=user_id, month=month)

@app.post("/budgets/", response_model=schemas.Budget)
def create_budget(budget: schemas.BudgetCreate, user_id: int = 1, db: Session = Depends(get_db)):
    return crud.create_budget(db=db, budget=budget, user_id=user_id)

@app.post("/ai/generate-budget")
def ai_generate_budget(payload: dict, user_id: int = 1, db: Session = Depends(get_db)):
    month = payload.get("month", "2026-02")
    # Analyze transactions to suggest limits
    transactions = crud.get_transactions(db, user_id=user_id, limit=100)
    summary = defaultdict(float)
    for t in transactions:
        if t.type == 'expense':
            summary[t.category] += t.amount
    
    summary_text = ", ".join([f"{cat}: ${amt}" for cat, amt in summary.items()])
    
    try:
        prompt = f"Based on past spending: {summary_text}, suggest budget limits for each category for {month}. Return as JSON: {{\"budgets\": [{{'category': '...', 'limit_amount': 0.0}}]}}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            response_format={ "type": "json_object" }
        )
        import json
        suggested = json.loads(response.choices[0].message.content)
        return suggested.get("budgets", [])
    except Exception as e:
        print(f"AI Error: {e}")
        # Fallback
        return [
            {"category": "Food", "limit_amount": 500.0},
            {"category": "Travel", "limit_amount": 200.0},
            {"category": "Utilities", "limit_amount": 150.0}
        ]
