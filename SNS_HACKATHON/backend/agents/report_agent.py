from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from database import SessionLocal
import crud
from datetime import datetime

class FinancialReport(BaseModel):
    summary: str = Field(description="Executive summary of financial health")
    income: float = Field(description="Total income")
    expenses: float = Field(description="Total expenses")
    savings: float = Field(description="Total savings (income - expenses)")
    cashflow: float = Field(description="Current cash flow")
    risk_level: str = Field(description="Risk assessment: low, medium, or high")
    recommendations: List[str] = Field(description="List of actionable recommendations")

class ReportAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ReportAgent",
            role="Generates comprehensive financial reports with AI-powered insights"
        )
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a comprehensive financial report with robust fallback.
        Guarantees a valid report is always returned.
        """
        user_id = input_data.get("user_id", 1)
        
        print(f"📊 ReportAgent: Generating financial report for user {user_id}")
        
        # Fetch transactions
        db = SessionLocal()
        try:
            transactions = crud.get_transactions(db, user_id=user_id, limit=100)
            
            # Calculate financial metrics
            income = sum(t.amount for t in transactions if t.type == 'income')
            expenses = sum(t.amount for t in transactions if t.type == 'expense')
            savings = income - expenses
            cashflow = savings
            
            # Determine risk level based on financial metrics
            if savings < 0:
                risk_level = "high"
            elif expenses > income * 0.7:
                risk_level = "medium"
            else:
                risk_level = "low"
            
            print(f"   Income: ${income}, Expenses: ${expenses}, Savings: ${savings}")
            
            # If no transactions, return minimal report
            if not transactions:
                return {
                    "summary": "No transactions found. Add your first transaction to get started with AI-powered financial insights.",
                    "income": 0.0,
                    "expenses": 0.0,
                    "savings": 0.0,
                    "cashflow": 0.0,
                    "risk_level": "low",
                    "recommendations": [
                        "Start by adding your income transactions",
                        "Track your daily expenses",
                        "Review your financial goals monthly"
                    ],
                    "generated_at": datetime.now().isoformat()
                }
            
            # Prepare transaction summary for AI
            tx_summary = "\n".join([
                f"- {t.description}: ${t.amount} ({t.type}) [{t.category}]"
                for t in transactions[:20]
            ])
            
            # Try AI-powered analysis first
            try:
                print("   🤖 Attempting AI-powered insights...")
                
                prompt = ChatPromptTemplate.from_template("""
You are a professional financial advisor analyzing business transactions.

Financial Overview:
- Total Income: ${income}
- Total Expenses: ${expenses}
- Net Savings: ${savings}
- Risk Level: {risk_level}

Recent Transactions:
{transactions}

Provide a professional financial report with:
1. A 2-3 sentence executive summary highlighting key insights
2. 3-5 specific, actionable recommendations based on the data

Return ONLY valid JSON:
{{
  "summary": "your executive summary here",
  "recommendations": ["recommendation 1", "recommendation 2", "recommendation 3"]
}}
""")
                
                parser = JsonOutputParser()
                chain = prompt | self.llm | parser
                
                ai_result = chain.invoke({
                    "income": income,
                    "expenses": expenses,
                    "savings": savings,
                    "risk_level": risk_level,
                    "transactions": tx_summary
                })
                
                print("   ✅ AI insights generated successfully")
                
                return {
                    "summary": ai_result.get("summary", f"Analyzed {len(transactions)} transactions with total savings of ${savings:.2f}"),
                    "income": float(income),
                    "expenses": float(expenses),
                    "savings": float(savings),
                    "cashflow": float(cashflow),
                    "risk_level": risk_level,
                    "recommendations": ai_result.get("recommendations", self._generate_fallback_recommendations(income, expenses, savings, risk_level)),
                    "generated_at": datetime.now().isoformat()
                }
                
            except Exception as e:
                print(f"   ⚠️  AI generation failed: {str(e)[:100]}")
                print("   📝 Using intelligent fallback recommendations")
                
                # Fallback: Return valid report with rule-based recommendations
                return {
                    "summary": f"Financial analysis complete. You have {len(transactions)} transactions with a net savings of ${savings:.2f}. " + 
                              (f"Your expenses are currently {(expenses/income*100):.1f}% of your income." if income > 0 else "Start tracking your income to get better insights."),
                    "income": float(income),
                    "expenses": float(expenses),
                    "savings": float(savings),
                    "cashflow": float(cashflow),
                    "risk_level": risk_level,
                    "recommendations": self._generate_fallback_recommendations(income, expenses, savings, risk_level),
                    "generated_at": datetime.now().isoformat()
                }
                
        except Exception as e:
            print(f"   ❌ Critical error in report generation: {e}")
            # Ultimate fallback - return minimal valid report
            return {
                "summary": "Report generation encountered an error. Please ensure your database is accessible and try again.",
                "income": 0.0,
                "expenses": 0.0,
                "savings": 0.0,
                "cashflow": 0.0,
                "risk_level": "medium",
                "recommendations": [
                    "Check system logs for detailed error information",
                    "Verify database connectivity",
                    "Contact support if the issue persists"
                ],
                "generated_at": datetime.now().isoformat()
            }
        finally:
            db.close()
    
    def _generate_fallback_recommendations(self, income: float, expenses: float, savings: float, risk_level: str) -> List[str]:
        """Generate intelligent recommendations based on financial metrics"""
        recs = []
        
        if savings < 0:
            recs.append("⚠️ Your expenses exceed your income. Prioritize reducing non-essential spending immediately.")
            recs.append("Consider additional income streams to improve your financial position.")
        elif savings > 0:
            recs.append("✅ Great job maintaining positive savings! Continue this momentum.")
            
        if income > 0:
            expense_ratio = expenses / income
            if expense_ratio > 0.8:
                recs.append(f"Your expenses are {expense_ratio*100:.1f}% of income. Aim to keep this below 70% for financial stability.")
            elif expense_ratio < 0.5:
                recs.append(f"Excellent expense management at {expense_ratio*100:.1f}% of income. Consider investing the surplus.")
        
        if len(recs) < 3:
            recs.extend([
                "Set up an emergency fund with 3-6 months of expenses",
                "Review and categorize all expenses monthly",
                "Track cash flow trends to identify improvement opportunities"
            ])
        
        return recs[:5]  # Return max 5 recommendations
