from typing import Any
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.state import AgentState
from tools.db_tool import query_database

class SQLQuery(BaseModel):
    """
    Structured output for the LLM to generate SQL.
    """
    sql: str = Field(description="SQL query to execute against SQLite")
    explanation: str = Field(description="Explanation of the query")

def retriever_node(state: AgentState):
    """
    Retrieves data from the database using a generated SQL query.
    """
    print(f"--- RETRIEVER NODE ---")
    
    plan = state["plan"]
    
    # If planner says no DB needed, skip
    if not plan.requires_db:
        return {"data": "No database access required."}
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(SQLQuery)
    
    system = """You are a specialized SQL Generator for SQLite.
    You have access to the following schemas:
    
    Table: transactions
    Columns: id (int), owner_id (int), amount (float), category (string), description (string), type (string 'income' or 'expense'), date (datetime)
    
    Table: insights
    Columns: id (int), owner_id (int), month (string YYYY-MM), health_score (float), ai_summary (text), created_at (datetime)
    
    Table: users
    Columns: id (int), name (string), email (string)
    
    Instructions:
    1. Generate a valid SQL query to answer the user's intent based on the plan.
    2. Assume the current user has user_id = 1 (for demo purposes). ALWAYS filter WHERE owner_id = 1 for transactions/insights.
    3. Return only the SQL query string in the 'sql' field.
    4. Do not delete or modify data, only SELECT.
    """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", "User Request: {user_input}\nPlanner Intent: {plan_intent}")
    ])
    
    chain = prompt | structured_llm
    
    query_result = chain.invoke({
        "user_input": state["user_input"],
        "plan_intent": plan.query_intent
    })
    
    print(f"Generated SQL: {query_result.sql}")
    
    # Execute the query using our tool
    try:
        data_json = query_database(query_result.sql)
        print(f"Data Retrieved: {data_json[:100]}...")
    except Exception as e:
        data_json = f"Error: {str(e)}"
        
    return {"data": data_json}
