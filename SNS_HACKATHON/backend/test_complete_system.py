"""
COMPLETE SYSTEM VERIFICATION
Tests all components end-to-end
"""
import asyncio
import requests
import json

BASE_URL = "http://localhost:8000"

async def test_complete_system():
    print("\n" + "="*60)
    print("BALANCEAI COMPLETE SYSTEM VERIFICATION")
    print("="*60)
    
    # Test 1: Backend Health
    print("\n[1/7] Testing Backend Health...")
    try:
        r = requests.get(f"{BASE_URL}/")
        print(f"✅ Backend: {r.json()['message']}")
    except Exception as e:
        print(f"❌ Backend not responding: {e}")
        return False
    
    # Test 2: Add Transaction
    print("\n[2/7] Testing Transaction Flow...")
    try:
        r = requests.post(f"{BASE_URL}/transactions/add", json={
            "description": "Test Coffee Purchase",
            "amount": 5.50,
            "category": "Food"
        })
        if r.status_code == 200:
            print(f"✅ Transaction added successfully")
        else:
            print(f"❌ Transaction failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Transaction error: {e}")
    
    # Test 3: Generate Report
    print("\n[3/7] Testing Report Generation...")
    try:
        r = requests.post(f"{BASE_URL}/reports/generate?user_id=1", timeout=30)
        if r.status_code == 200:
            report = r.json()
            print(f"✅ Report Generated")
            print(f"   - Income: ${report.get('income', 0)}")
            print(f"   - Expenses: ${report.get('expenses', 0)}")
            print(f"   - Risk Level: {report.get('risk_level', 'N/A')}")
            print(f"   - Report ID: {report.get('report_id', 'N/A')}")
            return report.get('report_id')
        else:
            print(f"❌ Report generation failed: {r.status_code} - {r.text[:200]}")
            return None
    except Exception as e:
        print(f"❌ Report error: {e}")
        return None
    
    return True

async def test_report_endpoints(report_id):
    if not report_id:
        print("\n[4/7] Skipping Report Endpoints (no report_id)")
        return
    
    print(f"\n[4/7] Testing Report Retrieval (ID: {report_id})...")
    try:
        r = requests.get(f"{BASE_URL}/reports/{report_id}")
        if r.status_code == 200:
            print("✅ Report retrieved successfully")
        else:
            print(f"❌ Report retrieval failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n[5/7] Testing Report Download...")
    try:
        r = requests.get(f"{BASE_URL}/reports/{report_id}/download")
        if r.status_code == 200:
            print(f"✅ Report download ready ({len(r.content)} bytes)")
        else:
            print(f"❌ Download failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n[6/7] Testing Reports List...")
    try:
        r = requests.get(f"{BASE_URL}/reports")
        if r.status_code == 200:
            reports = r.json().get('reports', [])
            print(f"✅ Found {len(reports)} reports")
        else:
            print(f"❌ List failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")

async def main():
    report_id = await test_complete_system()
    if report_id:
        await test_report_endpoints(report_id)
    
    print("\n[7/7] Testing Risk Analysis...")
    try:
        r = requests.post(f"{BASE_URL}/risk/analyze?user_id=1")
        if r.status_code == 200:
            print("✅ Risk analysis complete")
        else:
            print(f"⚠️  Risk analysis: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "="*60)
    print("✅ SYSTEM VERIFICATION COMPLETE")
    print("="*60)
    print("\nNext Steps:")
    print("1. Frontend: http://localhost:3000")
    print("2. Navigate to /reports")
    print("3. Click 'Analyze My Finances'")
    print("4. Download generated report\n")

if __name__ == "__main__":
    asyncio.run(main())
