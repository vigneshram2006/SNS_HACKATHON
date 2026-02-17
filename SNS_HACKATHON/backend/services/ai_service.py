import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

class AIService:
    _llm_instance: Optional[ChatGroq] = None

    @classmethod
    def get_llm(cls) -> ChatGroq:
        """
        Returns a singleton instance of the ChatGroq LLM.
        """
        if cls._llm_instance is None:
            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                raise ValueError("GROQ_API_KEY environment variable is not set")
            
            # Using current working Groq model
            cls._llm_instance = ChatGroq(
                api_key=api_key,
                model="llama-3.3-70b-versatile",
                temperature=0
            )
        return cls._llm_instance

ai_service = AIService()
