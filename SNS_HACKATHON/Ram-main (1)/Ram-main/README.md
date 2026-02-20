# AI Financial Copilot

An intelligent accounting agent for small businesses powered by OpenAI, FastAPI, and Next.js with Three.js visualizations.

## Tech Stack
- **Frontend**: Next.js (App Router), Tailwind CSS, Three.js, Chart.js, Framer Motion
- **Backend**: FastAPI, SQLAlchemy, Pydantic, Python-dotenv
- **Database**: SQLite (dev) / PostgreSQL (prod, Supabase ready)
- **AI**: OpenAI API (GPT-3.5/4)

## Prerequisites
- Node.js & npm
- Python 3.8+
- OpenAI API Key (optional for demo, required for AI features)

## Setup & Run

### 1. Backend
Navigate to `backend` directory:
```bash
cd backend
python -m venv venv
# Activate venv:
# Windows: .\venv\Scripts\Activate
# Mac/Linux: source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```
The backend runs at `http://localhost:8000`.

### 2. Frontend
Navigate to `frontend` directory:
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:3000` in your browser.

## Features
- **3D Dashboard**: Interactive financial visualization.
- **Smart Transactions**: Add transactions and let AI categorize them (requires OPENAI_API_KEY in `backend/.env`).
- **AI Insights**: Get personalized financial advice based on your spending.
- **Real-time Analytics**: Charts and health score updates instantly.

## Hackathon Notes
- Default database is SQLite (`sql_app.db`) for zero-config start.
- To use OpenAI, add your key to `backend/.env`.
