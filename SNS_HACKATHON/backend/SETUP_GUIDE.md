# Backend Setup and Run Guide

## Quick Start

### 1. Ensure you're in the backend directory
```powershell
cd backend
```

### 2. Activate virtual environment
```powershell
.\venv\Scripts\Activate
```

### 3. Install dependencies (if not already done)
```powershell
pip install -r requirements.txt
```

### 4. Create .env file with your Groq API key
```powershell
# Create .env file
echo GROQ_API_KEY=your_groq_api_key_here > .env
```

### 5. Start the FastAPI server
```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Expected Output
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Test the Backend
Open a new terminal and run:
```powershell
curl http://127.0.0.1:8000/
# Expected: {"message":"BalanceAI API Running"}

curl http://127.0.0.1:8000/agents/status
# Expected: JSON object with agent statuses
```

## Access API Documentation
Open in browser: http://127.0.0.1:8000/docs

## Troubleshooting

### Issue: "Module not found" errors
**Solution**: Reinstall requirements
```powershell
pip install -r requirements.txt
```

### Issue: "GROQ_API_KEY not found"
**Solution**: Create .env file in backend directory
```powershell
# Make sure you're in the backend directory
pwd
# Should show: ...\SNS_HACKATHON\backend

# Create .env file
echo GROQ_API_KEY=your_actual_key_here > .env
```

### Issue: Port 8000 already in use
**Solution**: Kill existing process or use different port
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Or use different port
uvicorn main:app --reload --port 8001
```

### Issue: CORS errors in frontend
**Solution**: Make sure backend CORS is configured correctly (already fixed in main.py)

## Environment Variables

Create `backend/.env` file with:
```env
GROQ_API_KEY=gsk_your_key_here
DATABASE_URL=sqlite:///./sql_app.db
GROQ_MODEL=llama-3.3-70b-versatile
```
