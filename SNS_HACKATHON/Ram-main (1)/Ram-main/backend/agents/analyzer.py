from typing import Any
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.state import AgentState

class Analysis(BaseModel):
    """Structured Analysis Output"""
    summary: str = Field(description="Summary of the data")
    insights: str = Field(description="Key insights derived from data")
    sentiment: str = Field(description="Financial sentiment (Positive, Neutral, Negative, Warn)")

def analyzer_node(state: AgentState):
    """
    Analyzes the retrieved data to extract insights.
    """
    print(f"--- ANALYZER NODE ---")
    
    data = state["data"]
    plan = state["plan"]
    
    # If no data needed, pass
    if not plan.requires_db or data is None or "Error" in data:
        return {"analysis": "No data retrieved or error occurred."}
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(Analysis)
    
    system = """You represent a Financial Analyst AI.
    Analyze the provided JSON data to answer the user's question.
    Identify trends, totals, anomalies, or summaries.
    Be concise but insightful.
    If the data is empty or '[]', mention that no records were found.
    """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", "User Question: {user_input}\nData Retrieved: {data}")
    ])
    
    chain = prompt | structured_llm
    
    result = chain.invoke({
        "user_input": state["user_input"],
        "data": data
    })
    
    print(f"Analysis: {result}")
    
    return {"analysis": result}
