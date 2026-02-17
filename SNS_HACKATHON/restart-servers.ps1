# BalanceAI - Quick Restart Script
# Run this script to restart both backend and frontend servers

Write-Host "🚀 BalanceAI - Restarting Servers..." -ForegroundColor Cyan
Write-Host ""

# Kill existing node and python processes
Write-Host "📌 Stopping existing servers..." -ForegroundColor Yellow
taskkill /F /IM node.exe 2>$null
taskkill /F /IM python.exe 2>$null
Start-Sleep -Seconds 2

# Start Backend
Write-Host ""
Write-Host "🔧 Starting Backend Server..." -ForegroundColor Green
Write-Host "   Port: 8000" -ForegroundColor Gray
Write-Host "   URL: http://127.0.0.1:8000" -ForegroundColor Gray

Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; .\venv\Scripts\Activate; uvicorn main:app --reload --host 0.0.0.0 --port 8000"

Start-Sleep -Seconds 5

# Start Frontend
Write-Host ""
Write-Host "🎨 Starting Frontend Server..." -ForegroundColor Green
Write-Host "   Port: 3000" -ForegroundColor Gray
Write-Host "   URL: http://localhost:3000" -ForegroundColor Gray

Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; Remove-Item -Recurse -Force .next -ErrorAction SilentlyContinue; npm run dev"

Start-Sleep -Seconds 3

Write-Host ""
Write-Host "✅ Servers Started!" -ForegroundColor Green
Write-Host ""
Write-Host "📊 Access Points:" -ForegroundColor Cyan
Write-Host "   Frontend:  http://localhost:3000" -ForegroundColor White
Write-Host "   Backend:   http://127.0.0.1:8000" -ForegroundColor White
Write-Host "   API Docs:  http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "🔍 Testing Backend..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/" -UseBasicParsing
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ Backend is responding!" -ForegroundColor Green
    }
} catch {
    Write-Host "⚠️  Backend might still be starting... Wait 10-15 seconds and check http://127.0.0.1:8000/" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "💡 Tip: Check the newly opened terminal windows for server logs" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit this script..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
