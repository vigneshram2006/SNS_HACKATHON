# 🚀 Multi-Agent AI Financial System

This project has been upgraded from a simple CRUD API to an **Intelligent Multi-Agent System** using **LangGraph** & **LangChain**.

## 🧠 Architecture Overview

The system uses a **State Graph** workflow where multiple specialized agents collaborate to solve user requests.

### 🔄 The Workflow

1.  **User Request** → Enters the system via `/agent/chat` endpoint.
2.  **Planner Agent** 🗓️
    *   Analyzes the intent.
    *   Decides if we need to query the database.
    *   Formulates a search strategy.
3.  **Retriever Agent** 🔍
    *   Generates safe SQL queries.
    *   Executes them against the SQLite database using a custom tool.
    *   Returns raw JSON data.
4.  **Analyzer Agent** 📊
    *   Ingests the raw data.
    *   Identifies trends, totals, and anomalies.
    *   Generates a financial sentiment analysis.
5.  **Formatter Agent** 📝
    *   Synthesizes all information.
    *   Drafts a friendly, human-readable response.
    *    cites data sources.

## 📂 Project Structure

```
backend/
 ├── agents/
 │     ├── state.py       # Defines the Graph State (TypedDict)
 │     ├── planner.py     # Intent classification & planning
 │     ├── retriever.py   # SQL Generation & Execution
 │     ├── analyzer.py    # Data Analysis & Insights
 │     └── formatter.py   # Final Response Generation
 ├── tools/
 │     └── db_tool.py     # Custom LangChain tool for SQLite
 ├── graph/
 │     └── workflow.py    # LangGraph StateGraph definition
 ├── main.py              # FastAPI app with new /agent/chat endpoint
 └── ...
```

## 🛠 Setup & Usage

### 1. Environment Variables
You MUST set your OpenAI API Key in `backend/.env`:
```
OPENAI_API_KEY=sk-your-key-here
```

### 2. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 3. Run the Backend
```bash
uvicorn main:app --reload
```

### 4. Run the Frontend
```bash
cd frontend
npm run dev
```

## 🤖 Capabilities

*   **Natural Language Queries**: "How much did I spend on food last month?"
*   **Database Reasoning**: "What is my highest expense category?"
*   **Financial Insights**: "Analyze my spending habits."
*   **General Chat**: "Hello, who are you?"

## 🏆 Hackathon Notes
This system demonstrates **Type-Safe Multi-Agent Orchestration** using LangGraph. It moves beyond simple RAG by enabling the AI to **actively query** and **reason** over structured SQL data.
