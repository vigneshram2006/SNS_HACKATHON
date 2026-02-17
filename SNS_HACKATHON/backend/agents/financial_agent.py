from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
import crud
from database import SessionLocal

class FinancialHealth(BaseModel):
    health_score: int = Field(description="Score 0-100")
    summary: str = Field(description="Brief financial summary")
    recommendations: List[str] = Field(description="Actionable advice")

class FinancialAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="FinancialAdvisor",
            role="Financial Analysis & Reporting"
        )
        
    def generate_report(self, user_id: int = 1) -> Dict[str, Any]:
        """Generate monthly report from transaction history."""
        db = SessionLocal()
        try:
            transactions = crud.get_transactions(db, user_id=user_id, limit=50) # Get recent
            tx_summary = "\n".join([f"{t.date}: {t.description} - ${t.amount} ({t.type})" for t in transactions])
            
            parser = JsonOutputParser(pydantic_object=FinancialHealth)
            
            template = """
            Analyze these transactions and provide a financial health report:
            {tx_summary}
            
            {format_instructions}
            """
            
            prompt = ChatPromptTemplate.from_template(template)
            chain = prompt | self.llm | parser
            
            result = chain.invoke({
                "tx_summary": tx_summary, 
                "format_instructions": parser.get_format_instructions()
            })
            
            # Save report to DB (as requested responsibilities: Generate reports)
            # We assume a schema for Reports exists (created earlier)
            # But crud needs schemas.ReportBase
            import schemas
            report_data = schemas.ReportBase(
                month="Current",
                health_score=float(result.get("health_score", 50)),
                ai_summary=result.get("summary", "No summary generated.")
            )
            crud.create_report(db, report_data, user_id)
            
            return result
            
        except Exception as e:
            print(f"Financial Agent Error: {e}")
            return {"health_score": 0, "summary": "Error generating report", "recommendations": []}
        finally:
            db.close()
            
    def run(self, context: Any) -> Dict[str, Any]:
        return self.generate_report(context.get("user_id", 1))
