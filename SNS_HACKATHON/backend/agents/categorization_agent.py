from typing import Dict, Any
from agents.base_agent import BaseAgent
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class CategorizationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Categorizer",
            role="Transaction Categorization"
        )
        
    def run(self, description: str) -> Dict[str, Any]:
        """Categorize a transaction description."""
        template = """
        You are an expert accountant. Categorize the following transaction description into exactly one of these categories:
        [Food, Travel, Utilities, Salary, Software, Office, Misc, Rent, Investment, Entertainment, Health, Education]
        
        Transaction: "{description}"
        
        Return ONLY the category name. Do not add any explanation or punctuation.
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | self.llm | StrOutputParser()
        
        try:
            category = chain.invoke({"description": description})
            return {"category": category.strip()}
        except Exception as e:
            print(f"Categorization Error: {e}")
            return {"category": "Misc"}
