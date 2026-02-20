from typing import Any
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.state import AgentState

class Plan(BaseModel):
    """Execution plan for the agent"""
    requires_db: bool = Field(description="Whether the query requires database access")
    explanation: str = Field(description="Reasoning for the plan")
    query_intent: str = Field(description="Intent of the user query suitable for SQL generation")

def planner_node(state: AgentState):
    """
    Analyzes the user request and creates a plan.
    """
    print(f"--- PLANNER NODE ---\nUser Input: {state['user_input']}")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(Plan)
    
    system = """You are a smart financial assistant planner.
    Your job is to read the user request and decide if we need to query the database.
    The database contains tables:
    - users (id, name, email)
    - transactions (id, owner_id, amount, category, description, type, date)
    - insights (id, user_id, month, health_score, ai_summary)
    
    If the user asks for personal data, transaction history, spending analysis, or insights, set requires_db to True.
    If the user asks general questions or greetings, set requires_db to False.
    Provide a improved query intent string that clearly describes what data is needed from the DB if applicable.
    """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", "{user_input}")
    ])
    
    chain = prompt | structured_llm
    result = chain.invoke({"user_input": state["user_input"]})
    
    print(f"Plan: {result}")
    
    return {"plan": result}
