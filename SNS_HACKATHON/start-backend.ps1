# BalanceAI - Quick Setup & Start Script (Python 3.12+ Compatible)

Write-Host "🚀 BalanceAI - Python 3.12+ Compatible Setup" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "🔍 Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "   $pythonVersion" -ForegroundColor Gray

# Navigate to backend
Set-Location -Path "$PSScriptRoot\backend"

Write-Host ""
Write-Host "📦 Installing/Updating dependencies..." -ForegroundColor Yellow
Write-Host "   (This removes ChromaDB and installs Python 3.12+ compatible packages)" -ForegroundColor Gray

# Activate venv if it exists
if (Test-Path ".\venv\Scripts\Activate.ps1") {
    .\venv\Scripts\Activate
    Write-Host "   ✅ Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  No venv found. Using system Python." -ForegroundColor Yellow
}

# Uninstall problematic packages
Write-Host ""
Write-Host "🧹 Removing ChromaDB and incompatible packages..." -ForegroundColor Yellow
pip uninstall -y chromadb sentence-transformers chroma-hnswlib hnswlib 2>$null

# Install requirements
Write-Host ""
Write-Host "📥 Installing requirements..." -ForegroundColor Yellow
pip install -q -r requirements.txt

Write-Host ""
Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "🚀 Starting Backend Server..." -ForegroundColor Cyan
Write-Host "   URL: http://127.0.0.1:8000" -ForegroundColor White
Write-Host "   API Docs: http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "Expected startup messages:" -ForegroundColor Gray
Write-Host "   ✅ MockVectorService initialized (in-memory, Python 3.12+ compatible)" -ForegroundColor Gray
Write-Host "   ✅ TransactionAgent: Groq LLM initialized successfully" -ForegroundColor Gray
Write-Host "   ✅ CategorizationAgent: Groq LLM initialized successfully" -ForegroundColor Gray
Write-Host "   ... (all 7 agents)" -ForegroundColor Gray
Write-Host "   INFO: Application startup complete." -ForegroundColor Gray
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
