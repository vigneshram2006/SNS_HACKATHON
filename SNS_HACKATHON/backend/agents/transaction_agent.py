from typing import Dict, Any
from agents.base_agent import BaseAgent
from database import SessionLocal
import crud, schemas
from datetime import datetime

class TransactionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TransactionManager",
            role="Transaction Validation & Storage"
        )
        
    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Validate and Save Transaction."""
        description = context.get("description")
        amount = context.get("amount")
        category = context.get("category", "Uncategorized")
        user_id = context.get("user_id", 1) # Default user 1 for demo
        
        # Validation Logic
        if not description or amount is None:
             return {"status": "error", "message": "Invalid transaction data"}
             
        try:
            # Create transaction object
            tx_data = schemas.TransactionCreate(
                description=description,
                amount=amount,
                category=category,
                date=datetime.now(),
                type="expense" if amount > 0 else "income" # Simple assumption or passed in context
            )
            
            # Save to DB
            db = SessionLocal()
            try:
                transaction = crud.create_user_transaction(db, tx_data, user_id)
                return {"status": "success", "transaction_id": transaction.id, "message": "Transaction saved successfully"}
            finally:
                db.close()
                
        except Exception as e:
            print(f"Transaction Agent Error: {e}")
            return {"status": "error", "message": str(e)}

    def get_metadata(self) -> Dict[str, str]:
        return {"name": self.name, "role": self.role}
