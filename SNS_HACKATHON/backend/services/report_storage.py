import os
import json
from datetime import datetime
from pathlib import Path

# Ensure reports directory exists
REPORTS_DIR = Path("services/reports")
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

class ReportStorage:
    @staticmethod
    def save_report(report_data: dict) -> str:
        """Save report as JSON file and return report_id"""
        report_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"report_{report_id}.json"
        filepath = REPORTS_DIR / filename
        
        report_with_metadata = {
            "report_id": report_id,
            "generated_at": datetime.now().isoformat(),
            **report_data
        }
        
        with open(filepath, 'w') as f:
            json.dump(report_with_metadata, f, indent=2)
        
        return report_id
    
    @staticmethod
    def get_report(report_id: str) -> dict:
        """Retrieve report by ID"""
        filename = f"report_{report_id}.json"
        filepath = REPORTS_DIR / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Report {report_id} not found")
        
        with open(filepath, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def list_reports() -> list:
        """List all reports"""
        reports = []
        for filepath in REPORTS_DIR.glob("report_*.json"):
            with open(filepath, 'r') as f:
                report = json.load(f)
                reports.append({
                    "report_id": report.get("report_id"),
                    "generated_at": report.get("generated_at"),
                    "risk_level": report.get("risk_level")
                })
        return sorted(reports, key=lambda x: x["generated_at"], reverse=True)
    
    @staticmethod
    def get_report_path(report_id: str) -> Path:
        """Get file path for report download"""
        filename = f"report_{report_id}.json"
        filepath = REPORTS_DIR / filename
        if not filepath.exists():
            raise FileNotFoundError(f"Report {report_id} not found")
        return filepath

report_storage = ReportStorage()
