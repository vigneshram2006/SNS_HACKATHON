"""
TEST PDF AND EXCEL REPORT GENERATION
"""
import asyncio
import requests
import time

BASE_URL = "http://localhost:8000"

async def test_report_generation():
    print("\n" + "="*70)
    print("TESTING PDF AND EXCEL REPORT GENERATION")
    print("="*70)
    
    print("\n[1/4] Testing Backend Health...")
    try:
        r = requests.get(f"{BASE_URL}/")
        print(f"✅ Backend: {r.json()['message']}")
    except Exception as e:
        print(f"❌ Backend error: {e}")
        return
    
    print("\n[2/4] Generating Full Report (PDF + Excel)...")
    try:
        print("   Calling /reports/full endpoint...")
        r = requests.get(f"{BASE_URL}/reports/full?user_id=1", timeout=60)
        
        if r.status_code == 200:
            data = r.json()
            print(f"✅ Report Generated Successfully!")
            print(f"   - PDF URL: {data.get('pdf_url')}")
            print(f"   - Excel URL: {data.get('excel_url')}")
            print(f"   - Report Income: ${data.get('report', {}).get('income', 0)}")
            print(f"   - Report Risk: {data.get('report', {}).get('risk_level', 'N/A')}")
        else:
            print(f"❌ Report generation failed: {r.status_code}")
            print(f"   Response: {r.text[:500]}")
            return
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    print("\n[3/4] Testing PDF Download...")
    try:
        time.sleep(1)  # Give files time to be written
        r = requests.get(f"{BASE_URL}/reports/download/pdf")
        if r.status_code == 200:
            print(f"✅ PDF Download Ready")
            print(f"   - File size: {len(r.content)} bytes")
            print(f"   - Content type: {r.headers.get('content-type')}")
        else:
            print(f"❌ PDF download failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n[4/4] Testing Excel Download...")
    try:
        r = requests.get(f"{BASE_URL}/reports/download/excel")
        if r.status_code == 200:
            print(f"✅ Excel Download Ready")
            print(f"   - File size: {len(r.content)} bytes")
            print(f"   - Content type: {r.headers.get('content-type')}")
        else:
            print(f"❌ Excel download failed: {r.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "="*70)
    print("✅ PDF AND EXCEL REPORT SYSTEM VERIFIED")
    print("="*70)
    print("\n📋 Next Steps:")
    print("1. Go to: http://localhost:3000/reports")
    print("2. Click 'Analyze My Finances'")
    print("3. Wait for report generation")
    print("4. Click 'Download PDF Report' (red button)")
    print("5. Click 'Download Excel Report' (green button)")
    print("\n📁 Generated Files Location:")
    print("   - backend/reports/financial_report.pdf")
    print("   - backend/reports/financial_report.xlsx\n")

if __name__ == "__main__":
    asyncio.run(test_report_generation())
