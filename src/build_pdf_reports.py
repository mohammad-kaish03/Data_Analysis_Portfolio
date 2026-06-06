import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# Define Paths
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
VIS_DIR = os.path.normpath(os.path.join(CURRENT_DIR, "..", "visualizations"))
REPORTS_DIR = os.path.normpath(os.path.join(CURRENT_DIR, "..", "reports"))
os.makedirs(REPORTS_DIR, exist_ok=True)

def create_executive_report(filename, title, domain, executive_summary, findings, charts):
    """Generates a highly structured, corporate-styled PDF document report."""
    pdf_path = os.path.join(REPORTS_DIR, filename)
    doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []
    
    # Typography Styles Setup
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('DocTitle', parent=styles['Heading1'], fontSize=24, textColor=colors.HexColor("#1b3a4b"), spaceAfter=15)
    meta_style = ParagraphStyle('MetaText', parent=styles['Normal'], fontSize=10, textColor=colors.gray, spaceAfter=20)
    h2_style = ParagraphStyle('SectionHeading', parent=styles['Heading2'], fontSize=14, textColor=colors.HexColor("#219ebc"), spaceBefore=15, spaceAfter=8)
    body_style = ParagraphStyle('BodyTextCustom', parent=styles['Normal'], fontSize=10.5, leading=15, textColor=colors.HexColor("#2b2d42"), spaceAfter=10)
    
    # Document Header Elements
    story.append(Paragraph(title, title_style))
    story.append(Paragraph(f"Domain: {domain}  |  Generated Automatically by Portfolio Pipeline Engine", meta_style))
    story.append(Spacer(1, 10))
    
    # Executive Summary Card (Styled Table Block)
    summary_p = Paragraph(f"<b>Executive Summary:</b> {executive_summary}", body_style)
    summary_table = Table([[summary_p]], colWidths=[530])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f4f6f7")),
        ('PADDING', (0,0), (-1,-1), 12),
        ('LINELEFT', (0,0), (0,-1), 3, colors.HexColor("#1b3a4b")),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(summary_table)
    story.append(Spacer(1, 20))
    
    # Core Empirical Findings
    story.append(Paragraph("Key Data Analytics Discoveries", h2_style))
    for finding in findings:
        story.append(Paragraph(f"• {finding}", body_style))
    story.append(Spacer(1, 15))
    
    # Embedded Dynamic Charts Visual Layer
    story.append(Paragraph("Statistical Visualizations", h2_style))
    for chart_name in charts:
        chart_path = os.path.join(VIS_DIR, chart_name)
        if os.path.exists(chart_path):
            story.append(Image(chart_path, width=480, height=240))
            story.append(Spacer(1, 15))
        else:
            story.append(Paragraph(f"<i>[Visualization Chart asset '{chart_name}' not generated yet]</i>", body_style))
            
    # Compile Everything together into PDF file structure
    doc.build(story)
    print(f"📄 Professional PDF Report compiled perfectly at: /reports/{filename}")

def main():
    print("==================================================================")
    print("⚙️ STARTING AUTOMATED CORPORATE PDF GENERATOR ENGINE")
    print("==================================================================\n")

    # ----------------------------------------------------
    # REPORT 1: RETAIL BUSINESS STRATEGY BRIEF
    # ----------------------------------------------------
    create_executive_report(
        filename="Project_1_Supermarket_Sales_Report.pdf",
        title="Supermarket Sales & Operational Velocity Audit",
        domain="Retail Logistics & Commerce Analytics",
        executive_summary="Comprehensive analytical deep-dive parsing 2,000 historical checkouts to isolate category growth tracks and hour-by-hour operational capacity limits. This document provides clear paths to maximize retail floor conversions.",
        findings=[
            "Total cumulative gross revenue registered at $519,280.69 across all lines.",
            "Health & Beauty emerged as the dominant department vertical, accounting for $96,970.32 (18.7%) of global volume.",
            "Hourly distribution tracking isolates peak checkout velocity at 18:00 (6:00 PM), suggesting intense post-work floor traffic.",
            "Strategic Recommendation: Implement target shelf restocks at 16:30 and transition secondary cashiers to active front lines by 17:30 daily."
        ],
        charts=["p1_product_revenue.png", "p1_hourly_traffic.png"]
    )

    # ----------------------------------------------------
    # REPORT 4: ASSET INVESTMENT STRUCTURAL BRIEF
    # ----------------------------------------------------
    create_executive_report(
        filename="Project_4_Real_Estate_Valuation_Report.pdf",
        title="Real Estate Asset Valuation & Risk Matrix Blueprint",
        domain="Financial Portfolio & Real Estate Capital Markets",
        executive_summary="Empirical evaluation testing structural parameters (square footage, building age, regional markers) across 300 properties to evaluate pricing variances. The goal is to isolate valuation determinants to optimize capital allocation.",
        findings=[
            "The baseline mean valuation index across the audited geography sits at $24,883,658.33.",
            "One-Way ANOVA hypothesis testing generated a definitive P-Value of 3.33e-22, mathematically proving geographic clustering is an independent price accelerator.",
            "City Center property holdings maintain an average pricing baseline of $33,149,793.81, outperforming suburban locations by 32%.",
            "Strategic Recommendation: Real estate fund allocations should decouple risk indexing from asset age structures and re-weight focus directly onto municipal sub-market development boundaries."
        ],
        charts=["p4_correlation_matrix.png", "p4_location_boxplots.png"]
    )

    print("\n==================================================================")
    print("✅ ALL PDF PORTFOLIO FILES GENERATED IN /reports/")
    print("==================================================================")

if __name__ == "__main__":
    main()