from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from services.vector_service import vector_service

class MemoryAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="MemoryKeeper",
            role="Long-term Financial Memory"
        )
        
    def store(self, content: str, metadata: Dict[str, Any], doc_id: str) -> bool:
        """Store financial context."""
        return vector_service.store_embedding(content, metadata, doc_id)

    def retrieve(self, query: str) -> List[Dict[str, Any]]:
        """Retrieve relevant context."""
        return vector_service.query_similar(query)

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generic run method.
        Input context can specify 'action': 'store' or 'retrieve'.
        """
        action = context.get("action", "store")
        
        if action == "store":
            content = context.get("content", "")
            metadata = context.get("metadata", {})
            doc_id = str(context.get("id", ""))
            success = self.store(content, metadata, doc_id)
            return {"status": "stored" if success else "failed"}
            
        elif action == "retrieve":
            query = context.get("query", "")
            results = self.retrieve(query)
            return {"results": results}
            
        return {"status": "unknown_action"}
