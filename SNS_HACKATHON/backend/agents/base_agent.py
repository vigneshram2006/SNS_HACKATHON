from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence
import os
from dotenv import load_dotenv

load_dotenv()

"""
Base Agent Class
All specialized agents inherit from this class.
"""
class BaseAgent:
    def __init__(self, name: str = "BaseAgent", role: str = "Base Agent"):
        self.name = name
        self.role = role
        self._llm: Optional[ChatGroq] = None

    @property
    def llm(self) -> ChatGroq:
        """Lazy-load LLM with proper error handling and validation"""
        if self._llm is None:
            groq_key = os.getenv("GROQ_API_KEY")
            
            if not groq_key:
                raise ValueError(
                    "❌ GROQ_API_KEY not found in environment variables. "
                    "Please set it in backend/.env file.\n"
                    "Example: GROQ_API_KEY=gsk_your_key_here"
                )
            
            if len(groq_key) < 20 or not groq_key.startswith("gsk_"):
                raise ValueError(
                    "❌ GROQ_API_KEY appears to be invalid. "
                    "It should start with 'gsk_' and be a long string."
                )
            
            try:
                self._llm = ChatGroq(
                    groq_api_key=groq_key,
                    model="llama-3.3-70b-versatile",
                    temperature=0,
                    timeout=30,
                    max_retries=2
                )
                print(f"✅ {self.name}: Groq LLM initialized successfully")
            except Exception as e:
                raise ValueError(f"❌ Failed to initialize Groq LLM: {str(e)}")
        
        return self._llm
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's task.
        Must be implemented by child classes.
        """
        raise NotImplementedError("Agents must implement the run() method")
    
    def get_metadata(self) -> Dict[str, Any]:
        """
        Return metadata about this agent.
        """
        return {
            "name": self.name,
            "role": self.role,
            "description": f"{self.role} - Specialized AI Agent",
            "status": "active"
        }
