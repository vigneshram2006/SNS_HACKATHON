from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

class RiskAssessment(BaseModel):
    is_risk: bool = Field(description="True if financial risk detected")
    risk_type: str = Field(description="Overspending, CashFlow, RevenueDrop, or None")
    alert_message: str = Field(description="Alert message for UI")

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RiskManager",
            role="Risk Detection & Prevention"
        )
        
    def analyze_transaction(self, transaction: Dict[str, Any]) -> Dict[str, Any]:
        """Detect risk in a single transaction."""
        
        parser = JsonOutputParser(pydantic_object=RiskAssessment)
        
        template = """
        Analyze this transaction for financial risk (Overspending, Cash flow, Revenue Drop, Fraud):
        Description: {description}
        Amount: ${amount}
        Category: {category}
        
        {format_instructions}
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | self.llm | parser
        
        try:
            result = chain.invoke({
                "description": transaction.get("description"),
                "amount": transaction.get("amount"),
                "category": transaction.get("category"),
                "format_instructions": parser.get_format_instructions()
            })
            return result
        except Exception as e:
            print(f"Risk Agent Error: {e}")
            return {"is_risk": False, "risk_type": "None", "alert_message": "Analysis failed"}

    def run(self, context: Any) -> Dict[str, Any]:
        return self.analyze_transaction(context)
