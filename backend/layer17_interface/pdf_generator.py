"""Layer 17: PDF Brief Generator"""
from typing import Dict
from datetime import datetime
from loguru import logger

async def generate_brief(alert: Dict) -> bytes:
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.colors import HexColor, black, white
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.units import cm
        import io
        
        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm,
            topMargin=2*cm, bottomMargin=2*cm)
        styles = getSampleStyleSheet()
        story = []
        
        orange = HexColor("#FF6600")
        dark = HexColor("#0a1628")
        
        title_style = ParagraphStyle("Title", parent=styles["Title"],
            textColor=orange, fontSize=20, spaceAfter=6)
        story.append(Paragraph("DRISHTI v5.3 SARVATRA — INTELLIGENCE BRIEF", title_style))
        story.append(Paragraph(f"Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')} | RESTRICTED", styles["Normal"]))
        story.append(Spacer(1, 0.5*cm))
        
        h2 = ParagraphStyle("H2", parent=styles["Heading2"], textColor=orange)
        story.append(Paragraph("EVENT SUMMARY", h2))
        story.append(Paragraph(alert.get("title","N/A"), styles["Normal"]))
        story.append(Spacer(1, 0.3*cm))
        
        score = alert.get("impact_score", {})
        story.append(Paragraph("IMPACT ASSESSMENT", h2))
        data = [
            ["India Impact Score", str(score.get("score","N/A"))],
            ["Alert Level", score.get("alert_level","N/A")],
            ["Confidence Interval", f"{score.get('ci_lower','N/A')} – {score.get('ci_upper','N/A')}"],
            ["Confidence", f"{score.get('confidence_pct',95)}%"],
        ]
        t = Table(data, colWidths=[6*cm, 10*cm])
        t.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),dark),("TEXTCOLOR",(0,0),(-1,0),white),
            ("GRID",(0,0),(-1,-1),0.5,HexColor("#cccccc")),("PADDING",(0,0),(-1,-1),6),
        ]))
        story.append(t)
        story.append(Spacer(1,0.3*cm))
        
        story.append(Paragraph("WHY THIS MATTERS TO INDIA", h2))
        story.append(Paragraph(alert.get("why_matters","Analysis pending"), styles["Normal"]))
        story.append(Spacer(1,0.3*cm))
        
        story.append(Paragraph("DISCLAIMER", styles["Normal"]))
        story.append(Paragraph("Probabilistic assessment. Not a deterministic prediction. For strategic planning only.", styles["Italic"]))
        
        doc.build(story)
        return buf.getvalue()
    except ImportError:
        logger.warning("ReportLab not installed"); return b""
    except Exception as e:
        logger.error(f"PDF generation: {e}"); return b""
