"""
SIMPLE REPORT TEST
Tests if report generation works end-to-end
"""
import asyncio
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

async def test_report():
    print("\n" + "="*60)
    print("TESTING REPORT GENERATION")
    print("="*60)
    
    print("\n[1/3] Testing Environment...")
    groq_key = os.getenv("GROQ_API_KEY")
    if groq_key:
        print(f"✅ GROQ_API_KEY found: {groq_key[:10]}...")
    else:
        print("❌ GROQ_API_KEY not found!")
        return
    
    print("\n[2/3] Testing Report Agent...")
    try:
        from agents.report_agent import ReportAgent
        agent = ReportAgent()
        
        # Test with mock data
        result = agent.run({"user_id": 1})
        
        print(f"✅ Report Generated!")
        print(f"   Income: ${result.get('income', 0)}")
        print(f"   Expenses: ${result.get('expenses', 0)}")
        print(f"   Savings: ${result.get('savings', 0)}")
        print(f"   Risk: {result.get('risk_level', 'N/A')}")
        print(f"   Recommendations: {len(result.get('recommendations', []))}")
        
    except Exception as e:
        print(f"❌ Report Agent Failed: {e}")
        import traceback
        traceback.print_exc()
        return
    
    print("\n[3/3] Testing Full Workflow...")
    try:
        from agents.orchestrator import orchestrator
        
        report = await orchestrator.generate_report(user_id=1)
        
        print(f"✅ Orchestrator Report Generated!")
        print(f"   Summary: {report.get('summary', 'N/A')[:80]}...")
        
    except Exception as e:
        print(f"❌ Orchestrator Failed: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*60)
    print("✅ TEST COMPLETE")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(test_report())
