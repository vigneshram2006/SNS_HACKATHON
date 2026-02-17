"""
Mock Vector Service - ChromaDB Replacement for Python 3.12+ Compatibility

This is a lightweight in-memory vector service that replaces ChromaDB
to ensure compatibility with Python 3.12+ and avoid chroma-hnswlib dependency issues.

For production, you would use a real vector database like Pinecone, Weaviate, or Qdrant.
This mock service maintains the same interface as the original VectorService.
"""

from typing import List, Dict, Any, Optional
import uuid
from datetime import datetime


class MockVectorService:
    """
    In-memory vector service that mimics ChromaDB interface.
    Stores documents in memory for the duration of the application runtime.
    
    Note: Data is NOT persisted across server restarts.
    This is intentional for hackathon/demo purposes.
    """
    
    def __init__(self):
        # In-memory storage for documents
        self.documents: Dict[str, Dict[str, Any]] = {}
        self.collection_name = "financial_memory"
        print(f"✅ MockVectorService initialized (in-memory, Python 3.12+ compatible)")
        print(f"⚠️  Note: Vector embeddings stored in memory only (no persistence)")
    
    def store_embedding(self, text: str, metadata: Dict[str, Any], doc_id: str) -> bool:
        """
        Store a document with metadata in memory.
        
        Args:
            text: The text content to store
            metadata: Additional metadata to store with the document
            doc_id: Unique identifier for the document
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Clean metadata to ensure all values are strings
            clean_metadata = {k: str(v) if v is not None else "" for k, v in metadata.items()}
            
            # Store document with metadata and timestamp
            self.documents[doc_id] = {
                "id": doc_id,
                "content": text,
                "metadata": clean_metadata,
                "timestamp": datetime.now().isoformat()
            }
            
            print(f"📝 Stored document: {doc_id[:8]}... ({len(text)} chars)")
            return True
            
        except Exception as e:
            print(f"❌ Vector Store Error: {e}")
            return False
    
    def query_similar(self, query_text: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve documents similar to the query.
        
        Since this is a mock service, we use simple keyword matching
        instead of actual vector similarity search.
        
        Args:
            query_text: The query string to search for
            n_results: Maximum number of results to return
            
        Returns:
            List of matching documents with metadata
        """
        try:
            if not self.documents:
                print("ℹ️  No documents in memory yet")
                return []
            
            # Simple keyword-based matching (mock similarity)
            query_lower = query_text.lower()
            query_words = set(query_lower.split())
            
            results = []
            
            for doc_id, doc in self.documents.items():
                content_lower = doc["content"].lower()
                content_words = set(content_lower.split())
                
                # Calculate simple word overlap score (0-1)
                if query_words:
                    overlap = len(query_words & content_words) / len(query_words)
                else:
                    overlap = 0
                
                # Include documents with any keyword match
                if overlap > 0 or query_lower in content_lower:
                    results.append({
                        "id": doc["id"],
                        "content": doc["content"],
                        "metadata": doc["metadata"],
                        "distance": 1 - overlap,  # Lower distance = more similar
                        "timestamp": doc.get("timestamp", "")
                    })
            
            # Sort by relevance (lowest distance first)
            results.sort(key=lambda x: x["distance"])
            
            # Limit to n_results
            results = results[:n_results]
            
            print(f"🔍 Query: '{query_text[:50]}...' - Found {len(results)} results")
            return results
            
        except Exception as e:
            print(f"❌ Vector Query Error: {e}")
            return []
    
    def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document from memory.
        
        Args:
            doc_id: Unique identifier of the document to delete
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if doc_id in self.documents:
                del self.documents[doc_id]
                print(f"🗑️  Deleted document: {doc_id[:8]}...")
                return True
            return False
        except Exception as e:
            print(f"❌ Delete Error: {e}")
            return False
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about stored documents.
        
        Returns:
            Dictionary with collection statistics
        """
        return {
            "total_documents": len(self.documents),
            "collection_name": self.collection_name,
            "storage_type": "in-memory (mock)",
            "persistent": False
        }
    
    def clear_all(self) -> bool:
        """
        Clear all documents from memory.
        
        Returns:
            bool: True if successful
        """
        try:
            self.documents.clear()
            print("🧹 Cleared all documents from memory")
            return True
        except Exception as e:
            print(f"❌ Clear Error: {e}")
            return False


# Create global singleton instance
vector_service = MockVectorService()


# For backwards compatibility, create aliases
class VectorService(MockVectorService):
    """Alias for backwards compatibility"""
    pass
