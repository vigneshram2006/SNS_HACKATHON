from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Dict, Any, Optional
from datetime import datetime
import crud, models, schemas
from database import engine, get_db
from agents.orchestrator import orchestrator
from services.agent_service import agent_service
import os

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="BalanceAI - Autonomous Multi-Agent Accounting System")

# CORS - Allow all origins for development
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in development
    allow_credentials=False,  # Must be False when using allow_origins=["*"]
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# --- Endpoints ---

@app.post("/transactions/add", response_model=Dict[str, Any])
async def add_transaction(transaction: schemas.TransactionCreate, user_id: int = 1, db: Session = Depends(get_db)):
    """
    User adds transaction -> Orchestrator runs full agent workflow.
    """
    # We delegate to Agent Service which calls Orchestrator
    try:
        result = await agent_service.process_transaction(
            description=transaction.description,
            amount=transaction.amount,
            date=str(datetime.now().date())
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/transactions/all", response_model=List[schemas.Transaction])
def get_all_transactions(user_id: int = 1, db: Session = Depends(get_db)):
    return crud.get_transactions(db, user_id=user_id, limit=100)

@app.post("/receivables/email")
async def generate_receivables_email(client_name: str, amount: float, due_date: str):
    """Generate collection email using Receivables Agent."""
    return await orchestrator.run_agent_task("receivables", {
        "action": "email",
        "client_name": client_name,
        "amount": amount,
        "due_date": due_date
    })

@app.get("/reports/monthly", response_model=List[schemas.Report])
def get_monthly_reports(user_id: int = 1, db: Session = Depends(get_db)):
    # Return previous reports from database
    return crud.get_reports(db, user_id=user_id)

@app.get("/reports/full")
async def generate_full_report(user_id: int = 1):
    """Generate comprehensive report with PDF and Excel downloads"""
    return await orchestrator.generate_reports_with_files(user_id=user_id)

@app.get("/reports/download/pdf")
async def download_pdf():
    """Download PDF financial report"""
    from fastapi.responses import FileResponse
    import os
    pdf_path = "reports/financial_report.pdf"
    if not os.path.exists(pdf_path):
        raise HTTPException(status_code=404, detail="PDF report not found. Generate a report first.")
    return FileResponse(
        path=pdf_path,
        filename="BalanceAI_Report.pdf",
        media_type="application/pdf"
    )

@app.get("/reports/download/excel")
async def download_excel():
    """Download Excel financial report"""
    from fastapi.responses import FileResponse
    import os
    excel_path = "reports/financial_report.xlsx"
    if not os.path.exists(excel_path):
        raise HTTPException(status_code=404, detail="Excel report not found. Generate a report first.")
    return FileResponse(
        path=excel_path,
        filename="BalanceAI_Report.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

@app.get("/reports")
async def get_all_reports():
    """Get list of all generated reports"""
    from services.report_storage import report_storage
    try:
        reports = report_storage.list_reports()
        return {"reports": reports}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/reports/{report_id}")
async def get_report_by_id(report_id: str):
    """Get specific report by ID"""
    from services.report_storage import report_storage
    try:
        report = report_storage.get_report(report_id)
        return report
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Report {report_id} not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/reports/{report_id}/download")
async def download_report(report_id: str):
    """Download report as JSON file"""
    from services.report_storage import report_storage
    from fastapi.responses import FileResponse
    try:
        filepath = report_storage.get_report_path(report_id)
        return FileResponse(
            path=filepath,
            media_type="application/json",
            filename=f"financial_report_{report_id}.json"
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Report {report_id} not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reports/generate")
async def generate_report_endpoint(user_id: int = 1):
    """Generate a new full financial report using Report Agent."""
    return await orchestrator.generate_report(user_id=user_id)

@app.get("/reports/full")
async def generate_full_report(user_id: int = 1):
    """Generate comprehensive report with PDF and Excel downloads"""
    return await orchestrator.generate_reports_with_files(user_id=user_id)

@app.get("/reports/download/pdf")
async def download_pdf():
    """Download PDF financial report"""
    from fastapi.responses import FileResponse
    import os
    pdf_path = "reports/financial_report.pdf"
    if not os.path.exists(pdf_path):
        raise HTTPException(status_code=404, detail="PDF report not found. Generate a report first.")
    return FileResponse(
        path=pdf_path,
        filename="BalanceAI_Report.pdf",
        media_type="application/pdf"
    )

@app.get("/reports/download/excel")
async def download_excel():
    """Download Excel financial report"""
    from fastapi.responses import FileResponse
    import os
    excel_path = "reports/financial_report.xlsx"
    if not os.path.exists(excel_path):
        raise HTTPException(status_code=404, detail="Excel report not found. Generate a report first.")
    return FileResponse(
        path=excel_path,
        filename="BalanceAI_Report.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

@app.post("/risk/analyze")
async def analyze_risk(user_id: int = 1, db: Session = Depends(get_db)):
    """Run risk analysis on recent transactions."""
    transactions = crud.get_transactions(db, user_id=user_id, limit=10)
    risks = []
    for t in transactions:
        res = await orchestrator.run_agent_task("risk", {
            "description": t.description,
            "amount": t.amount,
            "category": t.category
        })
        if res.get("is_risk"):
            risks.append({"transaction": t.description, "risk": res})
    return {"risk_report": risks}

@app.post("/receivables/analyze")
async def analyze_receivables(user_id: int = 1, db: Session = Depends(get_db)):
    """Analyze overdue receivables."""
    res = await orchestrator.run_agent_task("receivables", {"action": "check_overdue", "user_id": user_id})
    return res

@app.get("/agents/status")
def get_agents_status():
    return agent_service.get_agent_status()

@app.post("/agents/run/{agent_name}")
async def run_specific_agent(agent_name: str, input_data: Dict[str, Any]):
    try:
        return await agent_service.run_agent(agent_name, input_data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.post("/assistant/chat")
async def chat_with_assistant(query: str):
    """Chat with financial AI (using Memory Agent context)."""
    # Retrieve context
    context = await orchestrator.run_agent_task("memory", {"action": "retrieve", "query": query})
    
    # Use LLM to answer - simplistic approach here
    # In real app, we'd have a 'AssistantAgent'
    # But Orchestrator has 'memory', so we can use that.
    # Let's just use the Orchestrator's LLM (via BaseAgent style) or AI Service directly
    
    from services.ai_service import ai_service
    llm = ai_service.get_llm()
    
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    template = """
    You are BalanceAI, a financial assistant.
    Context from memory: {context}
    
    User Question: {question}
    
    Answer thoroughly and professionally.
    """
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | StrOutputParser()
    
    answer = chain.invoke({"context": context, "question": query})
    return {"answer": answer}

@app.get("/dashboard/summary")
def get_dashboard_summary(user_id: int = 1, db: Session = Depends(get_db)):
    """Income, expenses, profit, health score."""
    transactions = crud.get_transactions(db, user_id=user_id, limit=1000)
    income = sum(t.amount for t in transactions if t.type == 'income')
    expenses = sum(t.amount for t in transactions if t.type == 'expense')
    profit = income - expenses
    
    # Get latest report for health score
    reports = crud.get_reports(db, user_id=user_id, limit=1)
    health_score = reports[0].health_score if reports else 0
    
    return {
        "income": income,
        "expenses": expenses,
        "profit": profit,
        "health_score": health_score
    }

@app.get("/")
def root():
    return {"message": "BalanceAI API Running"}
