from abc import ABC, abstractmethod
from typing import Dict, Any, List

class BaseAgent(ABC):
    def __init__(self, name: str, role: str, description: str):
        self.name = name
        self.role = role
        self.description = description
        
    @abstractmethod
    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's task given the context.
        """
        pass

    def get_metadata(self) -> Dict[str, str]:
        return {
            "name": self.name,
            "role": self.role,
            "description": self.description
        }
