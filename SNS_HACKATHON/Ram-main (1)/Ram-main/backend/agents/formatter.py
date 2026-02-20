from typing import Any
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.state import AgentState

class FinalResponse(BaseModel):
    """Structured Final Response"""
    answer: str = Field(description="Friendly, detailed answer to the user")
    key_points: str = Field(description="Bullet points summary (optional)")
    data_source: str = Field(description="Source of information (Database or Knowledge)")

def formatter_node(state: AgentState):
    """
    Synthesizes the final response.
    """
    print(f"--- FORMATTER NODE ---")
    
    plan = state["plan"]
    data = state.get("data", None)
    analysis = state.get("analysis", None)
    
    # Check if plan is actually set (handle edge case)
    if not plan:
        planner_intent = "Direct Answer"
        requires_db = False
    else:
        planner_intent = plan.query_intent
        requires_db = plan.requires_db

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    structured_llm = llm.with_structured_output(FinalResponse)
    
    if not requires_db:
        # Just answer directly using internal knowledge or greeting
        # But wait, formatter needs access to conversation history or just user input?
        # The user input is available.
        system = """You are a helpful AI financial assistant.
        The user asked a general question or greeting that did not require database access.
        Answer them politely and offer help with specific financial tasks like checking transactions or insights.
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", system),
            ("human", "{user_input}")
        ])
        chain = prompt | structured_llm
        response = chain.invoke({"user_input": state["user_input"]})
        return {"final_response": response}

    # If DB was required
    system = """You are an AI financial assistant.
    Draft a final response to the user based on the gathered information.
    If database data was used, cite the insights.
    Be professional, encouraging, and clear.
    """
    
    # Prepare analysis string
    if hasattr(analysis, "summary"):
        analysis_str = f"Summary: {analysis.summary}\nInsights: {analysis.insights}\nSentiment: {analysis.sentiment}"
    else:
        analysis_str = str(analysis) if analysis else "No detailed analysis available."

    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", "User: {user_input}\nPlan Intent: {plan}\nData Summary: {analysis}")
    ])
    
    chain = prompt | structured_llm
    
    response = chain.invoke({
        "user_input": state["user_input"],
        "plan": planner_intent,
        "analysis": analysis_str
    })
    
    print(f"Final: {response.answer}")
    
    return {"final_response": response}
