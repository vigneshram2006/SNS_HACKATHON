from typing import Dict, Any, List
from .base import BaseAgent
import sys
import os

# Ensure backend directory is in path to import services
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.ai_service import ai_service

class BookkeeperAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="LedgerKeeper",
            role="Bookkeeper",
            description="Automates transaction recording, categorization, and closing monthly books."
        )

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Context expects: { "description": str, "amount": float, "date": str }
        """
        description = context.get("description", "")
        amount = context.get("amount", 0.0)
        
        # Use AI Service (Groq) to categorize
        category = ai_service.analyze_category(description, amount)
        
        return {
            "agent": self.name,
            "status": "Success",
            "category": category,
            "notes": f"categorized '{description}' as '{category}'"
        }

class ReceivablesAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="InvoiceChase",
            role="Receivables Manager",
            description="Chases unpaid invoices and drafts payment reminders."
        )

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Context expects: { "invoice_id": str, "client_name": str, "amount": float, "due_date": str }
        """
        client_name = context.get("client_name", "Valued Client")
        amount = context.get("amount", 0.0)
        due_date = context.get("due_date", "today")
        
        # Simulate AI drafting an email
        email_draft = ai_service.client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a professional receivables manager. Draft a polite but firm email reminder for an overdue invoice."},
                {"role": "user", "content": f"Client: {client_name}, Amount: ${amount}, Due Date: {due_date}"}
            ],
            model=ai_service.model,
            temperature=0.7,
            max_tokens=200
        ).choices[0].message.content

        return {
            "agent": self.name,
            "action": "Drafted Email",
            "email_content": email_draft
        }

class ReporterAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="FinSight",
            role="Financial Analyst",
            description="Prepares monthly reports and financial summaries."
        )

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Context expects: { "transactions": List[Dict] }
        """
        transactions = context.get("transactions", [])
        
        # Use existing service logic but wrapped in this agent
        insights = ai_service.generate_insights(transactions)
        
        return {
            "agent": self.name,
            "report": insights
        }

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RiskGuard",
            role="Risk Manager",
            description="Flags potential financial risks and anomalies before they worsen."
        )

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Context expects: { "transactions": List[Dict], "balance": float }
        """
        transactions = context.get("transactions", [])
        
        # Simple rule-based + AI logic for risk
        high_value_tx = [t for t in transactions if t.get('amount', 0) > 1000]
        
        risks = []
        if high_value_tx:
            risks.append(f"Detected {len(high_value_tx)} unusually high transactions > $1000.")
            
        return {
            "agent": self.name,
            "alerts": risks,
            "risk_level": "High" if risks else "Low"
        }
