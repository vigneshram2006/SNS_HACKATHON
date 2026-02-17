import asyncio
from agents.orchestrator import orchestrator
import os

async def main():
    print("Testing Transaction Processing...")
    try:
        res = await orchestrator.process_transaction(
            description="Business Lunch at Sushi Place",
            amount=85.50,
            date="2024-05-20"
        )
        print("Transaction Result:", res)
    except Exception as e:
        print(f"Transaction Error: {e}")

    print("\nTesting Report Generation...")
    try:
        report = await orchestrator.generate_report(user_id=1)
        print("Report Result:", report.keys()) # just keys to avoid spam
    except Exception as e:
        print(f"Report Error: {e}")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
