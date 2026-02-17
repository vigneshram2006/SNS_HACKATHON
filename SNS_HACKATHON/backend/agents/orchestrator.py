from typing import Dict, Any, List
from agents.transaction_agent import TransactionAgent
from agents.categorization_agent import CategorizationAgent
from agents.risk_agent import RiskAgent
from agents.financial_agent import FinancialAgent
from agents.receivables_agent import ReceivablesAgent
from agents.memory_agent import MemoryAgent
from agents.report_agent import ReportAgent
from services.report_storage import report_storage

class Orchestrator:
    def __init__(self):
        # Register all agents
        self.agents = {
            "transaction": TransactionAgent(),
            "categorization": CategorizationAgent(),
            "receivables": ReceivablesAgent(),
            "financial": FinancialAgent(),
            "risk": RiskAgent(),
            "memory": MemoryAgent(),
            "report": ReportAgent()
        }
        
    async def run_agent_task(self, agent_name: str, input_data: Any) -> Dict[str, Any]:
        """Route task to specific agent."""
        agent = self.agents.get(agent_name)
        if not agent:
            raise ValueError(f"Agent {agent_name} not found")
        return agent.run(input_data)
    
    async def generate_report(self, user_id: int = 1) -> Dict[str, Any]:
        """
        Complete report generation workflow:
        1. Financial Agent analyzes transactions
        2. Report Agent generates comprehensive report
        3. Memory Agent stores report context
        4. Save report as JSON file
        5. Return report with report_id
        """
        # Step 1: Run Financial Agent
        financial_data = self.agents["financial"].run({"user_id": user_id})
        
        # Step 2: Generate Report
        report = self.agents["report"].run({"user_id": user_id})
        
        # Step 3: Store in Memory
        import uuid
        doc_id = str(uuid.uuid4())
        summary = report.get("summary", "Financial Report")
        
        try:
            self.agents["memory"].run({
                "action": "store",
                "content": f"Report: {summary}. Risk: {report.get('risk_level')}. Recommendations: {', '.join(report.get('recommendations', []))}",
                "metadata": {
                    "type": "financial_report",
                    "risk_level": report.get("risk_level"),
                    "income": str(report.get("income", 0)),
                    "expenses": str(report.get("expenses", 0))
                },
                "id": doc_id
            })
        except Exception as e:
            print(f"Memory storage skipped: {e}")
        
        # Step 4: Save report to file
        try:
            report_id = report_storage.save_report(report)
            report["report_id"] = report_id
        except Exception as e:
            print(f"Report file save failed: {e}")
            report["report_id"] = None
        
        return report

    async def generate_reports_with_files(self, user_id: int = 1) -> Dict[str, Any]:
        """
        Generate comprehensive financial reports with downloadable PDF and Excel files
        
        Returns:
            dict: Report data with download URLs for PDF and Excel
        """
        from database import SessionLocal
        import crud
        from reports.report_generator import generate_pdf_report, generate_excel_report
        
        # Generate AI report
        report = await self.generate_report(user_id=user_id)
        
        # Fetch transactions for detailed reports
        db = SessionLocal()
        try:
            transactions = crud.get_transactions(db, user_id=user_id, limit=100)
            
            # Generate PDF report
            try:
                pdf_path = generate_pdf_report(report, transactions)
                print(f"✅ PDF report generated: {pdf_path}")
            except Exception as e:
                print(f"❌ PDF generation failed: {e}")
                pdf_path = None
            
            # Generate Excel report
            try:
                excel_path = generate_excel_report(report, transactions)
                print(f"✅ Excel report generated: {excel_path}")
            except Exception as e:
                print(f"❌ Excel generation failed: {e}")
                excel_path = None
            
            return {
                "report": report,
                "pdf_url": "/reports/download/pdf" if pdf_path else None,
                "excel_url": "/reports/download/excel" if excel_path else None,
                "pdf_path": pdf_path,
                "excel_path": excel_path
            }
        finally:
            db.close()

    async def process_transaction(self, description: str, amount: float, date: str) -> Dict[str, Any]:
        """
        Execute the full autonomous workflow:
        Categorize -> Risk Check -> Memory -> Save (Transaction Agent) -> Financial Update
        """
        # 1. Categorization
        cat_result = self.agents["categorization"].run(description)
        category = cat_result.get("category", "Uncategorized")
        
        # 2. Risk Detection
        risk_input = {
            "description": description,
            "amount": amount,
            "category": category
        }
        risk_result = self.agents["risk"].run(risk_input)
        
        # 3. Memory Storage (Store embedding for future context)
        import uuid
        doc_id = str(uuid.uuid4())
        memory_content = f"{date}: {description} - ${amount} ({category})"
        
        try:
            self.agents["memory"].run({
                "action": "store",
                "content": memory_content,
                "metadata": {
                    "type": "transaction",
                    "category": category,
                    "amount": str(amount),
                    "risk": risk_result.get("risk_type", "none")
                },
                "id": doc_id
            })
        except Exception as e:
            print(f"Memory storage skipped: {e}")
        
        # 4. Save Transaction
        tx_context = {
            "description": description,
            "amount": amount,
            "category": category,
            "user_id": 1,
        }
        save_result = self.agents["transaction"].run(tx_context)
        
        # 5. Financial Update
        financial_result = self.agents["financial"].run({"user_id": 1})
        
        return {
            "transaction_status": save_result,
            "category": category,
            "risk_analysis": risk_result,
            "financial_health": financial_result
        }
        
# Global instance
orchestrator = Orchestrator()
