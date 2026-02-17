"""
COMPLETE SYSTEM VALIDATION SCRIPT
Tests all endpoints and components
"""
import asyncio
import sys

async def test_system():
    print("=" * 60)
    print("BALANCEAI SYSTEM VALIDATION")
    print("=" * 60)
    
    # Test 1: Import all agents
    print("\n[1/5] Testing Agent Imports...")
    try:
        from agents.orchestrator import orchestrator
        from agents.report_agent import ReportAgent
        from agents.categorization_agent import CategorizationAgent
        from agents.risk_agent import RiskAgent
        from agents.financial_agent import FinancialAgent
        from agents.memory_agent import MemoryAgent
        from agents.transaction_agent import TransactionAgent
        from agents.receivables_agent import ReceivablesAgent
        print("✅ All 8 agents imported successfully")
    except Exception as e:
        print(f"❌ Agent import failed: {e}")
        return False
    
    # Test 2: Test database
    print("\n[2/5] Testing Database...")
    try:
        from database import SessionLocal
        import models, crud
        db = SessionLocal()
        count = db.query(models.Transaction).count()
        print(f"✅ Database connected ({count} transactions)")
        db.close()
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False
    
    # Test 3: Test Groq LLM
    print("\n[3/5] Testing Groq LLM...")
    try:
        from services.ai_service import AIService
        llm = AIService.get_llm()
        print(f" ✅ Groq LLM initialized successfully")
    except Exception as e:
        print(f"❌ LLM test failed: {e}")
        return False
    
    # Test 4: Test Report Agent directly
    print("\n[4/5] Testing Report Agent...")
    try:
        agent = ReportAgent()
        result = agent.run({"user_id": 1})
        print(f"✅ Report generated: {list(result.keys())}")
    except Exception as e:
        print(f"❌ Report Agent failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 5: Test Orchestrator
    print("\n[5/5] Testing Orchestrator...")
    try:
        report = await orchestrator.generate_report(user_id=1)
        print(f"✅ Orchestrator report: {list(report.keys())}")
    except Exception as e:
        print(f"❌ Orchestrator failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS PASSED - SYSTEM READY")
    print("=" * 60)
    return True

if __name__ == "__main__":
    result = asyncio.run(test_system())
    sys.exit(0 if result else 1)
