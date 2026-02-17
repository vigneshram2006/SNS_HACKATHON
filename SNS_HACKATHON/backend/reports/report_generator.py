"""
Financial Report Generator
Generates PDF and Excel reports from transaction data and AI insights
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import pandas as pd
from pathlib import Path
from typing import Dict, List, Any

# Ensure reports directory exists
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

def generate_pdf_report(report_data: Dict[str, Any], transactions: List[Any]) -> str:
    """
    Generate a PDF financial report
    
    Args:
        report_data: Dictionary with income, expenses, savings, risk_level, summary, recommendations
        transactions: List of transaction objects
        
    Returns:
        str: Path to generated PDF file
    """
    pdf_path = REPORTS_DIR / "financial_report.pdf"
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#3b82f6'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    title = Paragraph("BalanceAI Financial Report", title_style)
    story.append(title)
    
    # Generation date
    date_text = Paragraph(
        f"<i>Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</i>",
        styles['Normal']
    )
    story.append(date_text)
    story.append(Spacer(1, 0.3*inch))
    
    # Summary Section
    story.append(Paragraph("Financial Summary", heading_style))
    
    summary_data = [
        ['Metric', 'Amount'],
        ['Total Income', f"${report_data.get('income', 0):,.2f}"],
        ['Total Expenses', f"${report_data.get('expenses', 0):,.2f}"],
        ['Net Savings', f"${report_data.get('savings', 0):,.2f}"],
        ['Cash Flow', f"${report_data.get('cashflow', 0):,.2f}"],
        ['Risk Level', report_data.get('risk_level', 'N/A').upper()]
    ]
    
    summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
    ]))
    
    story.append(summary_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Executive Summary
    if report_data.get('summary'):
        story.append(Paragraph("Executive Summary", heading_style))
        summary_para = Paragraph(report_data['summary'], styles['Normal'])
        story.append(summary_para)
        story.append(Spacer(1, 0.3*inch))
    
    # Recommendations
    if report_data.get('recommendations'):
        story.append(Paragraph("AI Recommendations", heading_style))
        for i, rec in enumerate(report_data['recommendations'], 1):
            rec_text = Paragraph(f"<b>{i}.</b> {rec}", styles['Normal'])
            story.append(rec_text)
            story.append(Spacer(1, 0.1*inch))
        story.append(Spacer(1, 0.3*inch))
    
    # Transaction Table
    story.append(PageBreak())
    story.append(Paragraph("Transaction Details", heading_style))
    
    if transactions:
        tx_data = [['Date', 'Description', 'Category', 'Type', 'Amount']]
        for tx in transactions[:50]:  # Limit to 50 transactions
            tx_data.append([
                str(getattr(tx, 'date', 'N/A'))[:10] if hasattr(tx, 'date') else 'N/A',
                str(getattr(tx, 'description', 'N/A'))[:40],
                str(getattr(tx, 'category', 'N/A')),
                str(getattr(tx, 'type', 'N/A')),
                f"${float(getattr(tx, 'amount', 0)):,.2f}"
            ])
        
        tx_table = Table(tx_data, colWidths=[1*inch, 2.5*inch, 1.2*inch, 0.8*inch, 1*inch])
        tx_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))
        story.append(tx_table)
    else:
        story.append(Paragraph("<i>No transactions available</i>", styles['Normal']))
    
    # Build PDF
    doc.build(story)
    return str(pdf_path)


def generate_excel_report(report_data: Dict[str, Any], transactions: List[Any]) -> str:
    """
    Generate an Excel financial report with multiple sheets
    
    Args:
        report_data: Dictionary with income, expenses, savings, risk_level, summary, recommendations
        transactions: List of transaction objects
        
    Returns:
        str: Path to generated Excel file
    """
    excel_path = REPORTS_DIR / "financial_report.xlsx"
    
    with pd.ExcelWriter(str(excel_path), engine='openpyxl') as writer:
        
        # Sheet 1: Summary
        summary_df = pd.DataFrame({
            'Metric': ['Total Income', 'Total Expenses', 'Net Savings', 'Cash Flow', 'Risk Level'],
            'Value': [
                f"${report_data.get('income', 0):,.2f}",
                f"${report_data.get('expenses', 0):,.2f}",
                f"${report_data.get('savings', 0):,.2f}",
                f"${report_data.get('cashflow', 0):,.2f}",
                report_data.get('risk_level', 'N/A').upper()
            ]
        })
        
        # Add executive summary
        if report_data.get('summary'):
            summary_df = pd.concat([
                summary_df,
                pd.DataFrame({
                    'Metric': ['', 'Executive Summary'],
                    'Value': ['', report_data['summary']]
                })
            ], ignore_index=True)
        
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Sheet 2: Transactions
        if transactions:
            tx_data = []
            for tx in transactions:
                tx_data.append({
                    'Date': str(getattr(tx, 'date', 'N/A')),
                    'Description': str(getattr(tx, 'description', 'N/A')),
                    'Category': str(getattr(tx, 'category', 'N/A')),
                    'Type': str(getattr(tx, 'type', 'N/A')),
                    'Amount': float(getattr(tx, 'amount', 0))
                })
            
            tx_df = pd.DataFrame(tx_data)
            tx_df.to_excel(writer, sheet_name='Transactions', index=False)
        
        # Sheet 3: Recommendations
        if report_data.get('recommendations'):
            rec_df = pd.DataFrame({
                'No.': list(range(1, len(report_data['recommendations']) + 1)),
                'Recommendation': report_data['recommendations']
            })
            rec_df.to_excel(writer, sheet_name='Recommendations', index=False)
        
        # Add metadata sheet
        metadata_df = pd.DataFrame({
            'Property': ['Generated By', 'Generated On', 'Report Type'],
            'Value': [
                'BalanceAI Financial Copilot',
                datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'Monthly Financial Report'
            ]
        })
        metadata_df.to_excel(writer, sheet_name='Metadata', index=False)
    
    return str(excel_path)
