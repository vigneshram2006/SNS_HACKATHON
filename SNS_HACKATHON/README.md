# BalanceAI - Autonomous Multi-Agent Accounting System

<div align="center">

![Status](https://img.shields.io/badge/status-production--ready-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Node](https://img.shields.io/badge/node-18+-green)

**The Future of Autonomous Accounting Powered by AI**

[Features](#-features) • [Quick Start](#-quick-start) • [Architecture](#-architecture) • [Documentation](#-documentation) • [Demo](#-demo)

</div>

---

## 🎯 Overview

**BalanceAI** is a production-grade AI Financial Copilot built with a sophisticated multi-agent architecture. It leverages the power of Large Language Models (LLMs) to provide autonomous financial management, intelligent transaction categorization, risk analysis, and comprehensive reporting for small businesses.

### Why BalanceAI?

- **🤖 True Multi-Agent AI** - 8 specialized AI agents working autonomously
- **⚡ Lightning Fast** - Groq-powered inference with <1s response times
- **🧠 Persistent Memory** - ChromaDB vector storage for long-term context
- **📊 Intelligent Insights** - AI-generated financial reports and recommendations
- **🎨 Beautiful UI** - Modern, animated, professional interface
- **🔒 Production Ready** - Comprehensive error handling and graceful degradation

---

## ✨ Features

### Core Capabilities

- **Smart Transaction Management**
  - Automatic AI-powered categorization (Food, Travel, Office, Marketing, etc.)
  - Real-time risk detection and anomaly alerts
  - Intelligent duplicate detection

- **AI Financial Reports**
  - Comprehensive analysis with actionable insights
  - Risk level assessment (Low, Medium, High)
  - Personalized recommendations
  - Downloadable JSON reports for audit trails

- **Multi-Agent Intelligence**
  - **TransactionAgent** - Validates and records transactions
  - **CategorizationAgent** - Intelligent transaction categorization
  - **RiskAgent** - Detects financial anomalies
  - **FinancialAgent** - Calculates metrics and health scores
  - **ReportAgent** - Generates comprehensive reports
  - **ReceivablesAgent** - Manages overdue invoices
  - **MemoryAgent** - Long-term context and learning
  - **Orchestrator** - Coordinates all agents seamlessly

- **Real-time Dashboard**
  - Live financial metrics
  - Interactive visualizations with Chart.js
  - Health score tracking
  - Cash flow analysis

- **Receivables Management**
  - AI-generated collection emails
  - Overdue invoice tracking
  - Automated follow-up suggestions

---

## 🚀 Quick Start

### Prerequisites

- **Node.js** 18+ and npm
- **Python** 3.8+
- **Groq API Key** (free tier available at [console.groq.com](https://console.groq.com))

### Installation

#### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd SNS_HACKATHON
```

#### 2️⃣ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\Activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo GROQ_API_KEY=your_groq_api_key_here > .env
```

#### 3️⃣ Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Create environment file
echo NEXT_PUBLIC_API_URL=http://127.0.0.1:8000 > .env.local
```

### Running the Application

#### Start Backend (Terminal 1)

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: **http://localhost:8000**  
API Documentation: **http://localhost:8000/docs**

#### Start Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

Frontend will be available at: **http://localhost:3000**

---

## 🏗️ Architecture

### Tech Stack

#### Backend
- **Framework**: FastAPI (high-performance async Python)
- **AI/ML**: LangChain 0.2 + Groq LLM (`llama-3.3-70b-versatile`)
- **Vector DB**: ChromaDB with Sentence Transformers
- **Database**: SQLAlchemy + SQLite (PostgreSQL ready)
- **Validation**: Pydantic v2

#### Frontend
- **Framework**: Next.js 16 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS v4
- **Animations**: Framer Motion
- **3D Graphics**: Three.js + React Three Fiber
- **Charts**: Chart.js + react-chartjs-2
- **HTTP Client**: Axios

### System Flow

```
User Input → FastAPI → Orchestrator
                           ↓
        ┌──────────────────┴──────────────────┐
        ↓                  ↓                   ↓
 Categorization       Risk Agent        Memory Agent
     Agent                ↓                   ↓
        ↓            Risk Analysis      ChromaDB Storage
        ↓                  ↓                   ↓
 Transaction Agent ← Financial Agent ← Report Agent
        ↓
    SQLite DB → Dashboard UI
```

### Project Structure

```
SNS_HACKATHON/
├── backend/
│   ├── agents/                 # AI Agent modules
│   │   ├── base_agent.py       # Base agent class
│   │   ├── orchestrator.py     # Agent coordinator
│   │   ├── categorization_agent.py
│   │   ├── financial_agent.py
│   │   ├── receivables_agent.py
│   │   ├── report_agent.py
│   │   ├── risk_agent.py
│   │   ├── memory_agent.py
│   │   └── transaction_agent.py
│   ├── services/               # Business logic
│   │   ├── ai_service.py       # Groq LLM integration
│   │   ├── vector_service.py   # ChromaDB management
│   │   ├── agent_service.py    # Agent coordination
│   │   ├── report_storage.py   # Report persistence
│   │   └── reports/            # Generated report files
│   ├── chroma_db/              # Vector memory storage
│   ├── main.py                 # FastAPI application
│   ├── models.py               # Database models
│   ├── schemas.py              # Pydantic schemas
│   ├── crud.py                 # Database operations
│   ├── database.py             # DB configuration
│   └── requirements.txt
├── frontend/
│   ├── app/                    # Next.js pages
│   │   ├── page.tsx            # Dashboard
│   │   ├── reports/            # Reports page
│   │   ├── transactions/       # Transactions page
│   │   ├── receivables/        # Receivables management
│   │   ├── risk/               # Risk analysis
│   │   ├── agents/             # Agent status
│   │   └── assistant/          # AI chat interface
│   ├── components/             # React components
│   │   ├── Dashboard.tsx
│   │   ├── ReportPanel.tsx
│   │   ├── Sidebar.tsx
│   │   └── ...
│   ├── lib/
│   │   └── api.ts              # API client
│   └── package.json
├── README.md
├── SYSTEM_DOCUMENTATION.md     # Detailed system docs
├── FIXES_DOCUMENTATION.md      # Bug fixes & solutions
└── PDF_EXCEL_REPORTS_DOCUMENTATION.md
```

---

## 📡 API Endpoints

### Transactions
- `POST /transactions/add` - Add new transaction with AI processing
- `GET /transactions/all` - Retrieve all transactions

### Reports
- `POST /reports/generate` - Generate AI-powered financial report
- `GET /reports` - List all generated reports
- `GET /reports/{report_id}` - Get specific report details
- `GET /reports/{report_id}/download` - Download report as JSON
- `GET /reports/monthly` - Get monthly report summaries

### Risk Analysis
- `POST /risk/analyze` - Analyze financial risks across transactions

### Receivables
- `POST /receivables/email` - Generate AI collection email
- `POST /receivables/analyze` - Check overdue invoices

### Agents
- `GET /agents/status` - Check health status of all agents
- `POST /agents/run/{agent_name}` - Run a specific agent manually

### Dashboard
- `GET /dashboard/summary` - Get financial summary (income, expenses, profit, health score)

### Assistant
- `POST /assistant/chat` - Chat with AI financial assistant

---

## 🧪 Testing

Run the complete system test:

```bash
cd backend
python test_complete_system.py
```

Expected output:
```
✅ Backend: BalanceAI API Running
✅ Transaction added successfully
✅ Report Generated
✅ Report retrieved successfully
✅ Report download ready
✅ Found N reports
✅ Risk analysis complete
```

---

## 🎨 User Interface

### Pages

1. **Dashboard** (`/`) - Real-time financial overview with metrics and charts
2. **Transactions** (`/transactions`) - Add and manage transactions
3. **Reports** (`/reports`) - Generate and download AI reports
4. **Receivables** (`/receivables`) - Invoice and payment management
5. **Risk Analysis** (`/risk`) - Financial risk dashboard
6. **Agent Status** (`/agents`) - Monitor AI agent health
7. **AI Assistant** (`/assistant`) - Chat with financial copilot

### Key Features
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Dark Mode** - Easy on the eyes
- **Real-time Updates** - Live data synchronization
- **Smooth Animations** - Powered by Framer Motion
- **Interactive Charts** - Beautiful data visualizations

---

## 📊 Report Structure

Generated AI reports include:

```json
{
  "report_id": "20260217_143000",
  "generated_at": "2026-02-17T14:30:00",
  "summary": "AI-generated executive summary with key insights",
  "income": 15000.00,
  "expenses": 8500.00,
  "savings": 6500.00,
  "cashflow": 6500.00,
  "risk_level": "low",
  "recommendations": [
    "Increase marketing budget by 10% to capitalize on growth",
    "Office costs are 15% above industry average - review subscriptions",
    "Strong cash position - consider investing in automation tools"
  ],
  "insights": {
    "spending_patterns": "...",
    "revenue_trends": "...",
    "cost_optimization": "..."
  }
}
```

---

## 🔧 Configuration

### Backend Environment Variables

Create `backend/.env`:

```env
# Required
GROQ_API_KEY=your_groq_api_key_here

# Optional (defaults shown)
DATABASE_URL=sqlite:///./sql_app.db
GROQ_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

### Frontend Environment Variables

Create `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

---

## 🎓 Demo Workflow

### 1. Add a Transaction
- Navigate to Dashboard
- Enter transaction details (e.g., "Client meeting lunch - $45")
- AI automatically categorizes as "Food & Dining"
- Risk agent validates the transaction
- Memory agent stores context

### 2. Generate Report
- Go to `/reports`
- Click **"Analyze My Finances"**
- Groq LLM analyzes all transactions in <1 second
- View comprehensive report with insights

### 3. Download Report
- Click download button on any report
- JSON file downloads for audit purposes
- Reports stored persistently

### 4. Monitor Agents
- Visit `/agents` page
- See all 8 agents and their status
- Run individual agents manually

---

## 🚨 Known Issues & Solutions

### ChromaDB on Windows
- May encounter `pyo3_runtime.PanicException`
- System implements graceful degradation
- Core features continue to work without vector memory
- See `FIXES_DOCUMENTATION.md` for details

### Port Conflicts
- Backend default: 8000
- Frontend default: 3000
- Change ports if needed in respective config files

---

## 📚 Documentation

- **[SYSTEM_DOCUMENTATION.md](./SYSTEM_DOCUMENTATION.md)** - Complete system architecture and technical details
- **[FIXES_DOCUMENTATION.md](./FIXES_DOCUMENTATION.md)** - Bug fixes and troubleshooting
- **[PDF_EXCEL_REPORTS_DOCUMENTATION.md](./PDF_EXCEL_REPORTS_DOCUMENTATION.md)** - Report generation details
- **API Docs** - http://localhost:8000/docs (when backend is running)

---

## 🛠️ Development

### Adding a New Agent

1. Create new agent in `backend/agents/your_agent.py`
2. Inherit from `BaseAgent`
3. Implement `process()` method
4. Register in `orchestrator.py`

Example:
```python
from agents.base_agent import BaseAgent

class YourAgent(BaseAgent):
    async def process(self, input_data):
        # Your agent logic here
        return {"result": "success"}
```

### Adding a New API Endpoint

1. Add route in `backend/main.py`
2. Create corresponding schema in `schemas.py`
3. Update frontend API client in `frontend/lib/api.ts`

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Groq** - For ultra-fast LLM inference
- **LangChain** - For agent orchestration framework
- **Vercel** - For Next.js framework
- **FastAPI** - For high-performance backend

---

## 📞 Support

For questions, issues, or feature requests:
- Open an issue on GitHub
- Check existing documentation
- Review API docs at http://localhost:8000/docs

---

<div align="center">

**Built with ❤️ for SNS Hackathon**

🚀 **BalanceAI - Autonomous Accounting, Simplified**

[⬆ Back to Top](#balanceai---autonomous-multi-agent-accounting-system)

</div>
