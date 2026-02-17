from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
import crud
from database import SessionLocal
from datetime import datetime

class EmailDraft(BaseModel):
    subject: str = Field(description="Email subject line")
    body: str = Field(description="Polite but firm email body")

class ReceivablesAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ReceivablesManager",
            role="Receivables Tracking & Collection"
        )

    def check_overdue(self, user_id: int) -> List[Dict[str, Any]]:
        """Identify overdue invoices."""
        db = SessionLocal()
        overdue = []
        try:
            receivables = crud.get_receivables(db, user_id=user_id)
            now = datetime.now()
            for r in receivables:
                if r.status == "Unpaid" and r.due_date < now:
                    overdue.append({
                        "client": r.client_name,
                        "amount": r.amount,
                        "due_date": str(r.due_date)
                    })
                    # Ideally update status to 'Overdue' in DB
        finally:
            db.close()
        return overdue

    def generate_email(self, client_name: str, amount: float, due_date: str) -> Dict[str, Any]:
        """Draft a payment reminder email."""
        parser = JsonOutputParser(pydantic_object=EmailDraft)
        
        template = """
        Draft a professional payment reminder email for an overdue invoice.
        Client: {client_name}
        Amount Due: ${amount}
        Due Date: {due_date}
        
        Tone: Polite but firm.
        {format_instructions}
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | self.llm | parser
        
        try:
            result = chain.invoke({
                "client_name": client_name,
                "amount": amount,
                "due_date": due_date,
                "format_instructions": parser.get_format_instructions()
            })
            return result
        except Exception as e:
            return {"subject": "Invoice Reminder", "body": "Please pay your invoice."}

    def run(self, context: Any) -> Dict[str, Any]:
        # Context can specify action
        action = context.get("action", "email")
        if action == "check_overdue":
            return {"overdue_invoices": self.check_overdue(context.get("user_id", 1))}
        else:
            return self.generate_email(
                context.get("client_name", "Client"),
                context.get("amount", 0.0),
                context.get("due_date", "Today")
            )
