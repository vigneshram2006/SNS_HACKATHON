import os
from typing import List, Dict, Any

# Ensure directory exists
os.makedirs("./chroma_db", exist_ok=True)

class VectorStore:
    def __init__(self):
        self._client = None
        self._collection = None
    
    @property
    def client(self):
        if self._client is None:
            import chromadb
            from chromadb.utils import embedding_functions
            self._client = chromadb.PersistentClient(path="./chroma_db")
        return self._client
    
    @property
    def collection(self):
        if self._collection is None:
            import chromadb
            from chromadb.utils import embedding_functions
            
            # Ensure client is initialized
            if self._client is None:
                self._client = chromadb.PersistentClient(path="./chroma_db")
                
            embedding_fn = embedding_functions.DefaultEmbeddingFunction()
            self._collection = self._client.get_or_create_collection(
                name="transactions",
                embedding_function=embedding_fn
            )
        return self._collection

    def add_transaction(self, transaction_id: str, description: str, metadata: Dict[str, Any]):
        """
        Adds a transaction to the vector store.
        Metadata should include: amount, category, date, type.
        """
        # Convert non-string metadata to string or appropriate types for Chroma
        # Chroma supports string, int, float, bool in metadata
        clean_metadata = {
            "amount": float(metadata.get("amount", 0.0)),
            "category": str(metadata.get("category", "")),
            "type": str(metadata.get("type", "")),
            "date": str(metadata.get("date", "")),
            "user_id": int(metadata.get("user_id", 0))
        }

        self.collection.add(
            documents=[description],
            metadatas=[clean_metadata],
            ids=[str(transaction_id)]
        )

    def search_transactions(self, query: str, n_results: int = 5, user_id: int = None) -> List[Dict[str, Any]]:
        """
        Semantically search for transactions.
        """
        where_filter = {}
        if user_id:
            where_filter["user_id"] = user_id

        results = self.collection.query(
            query_texts=[query],
            n_results=n_results,
            where=where_filter if user_id else None
        )
        
        # Format results
        formatted_results = []
        if results['ids']:
            for i in range(len(results['ids'][0])):
                item = {
                    "id": results['ids'][0][i],
                    "description": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i] if results['distances'] else None
                }
                formatted_results.append(item)
                
        return formatted_results

    def delete_transaction(self, transaction_id: str):
        self.collection.delete(ids=[str(transaction_id)])

# Global instance
vector_db = VectorStore()
