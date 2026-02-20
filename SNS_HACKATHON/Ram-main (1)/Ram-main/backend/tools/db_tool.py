from langchain_core.tools import tool
from sqlalchemy import text
from database import SessionLocal
import json

@tool
def query_database(query: str) -> str:
    """
    Executes a SQL query against the database and returns the results as a JSON string.
    Use this tool to retrieve financial data, transactions, insights, or user information.
    The query should be a valid SQL SELECT statement.
    """
    try:
        db = SessionLocal()
        result = db.execute(text(query))
        rows = result.fetchall()
        column_names = result.keys()
        
        data = [dict(zip(column_names, row)) for row in rows]
        db.close()
        return json.dumps(data, default=str)
    except Exception as e:
        return f"Error executing query: {str(e)}"
