from io import BytesIO
from flask import send_file

def make_report(analysis):
    result = analysis.data or {}
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import inch
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
        stream = BytesIO()
        document = SimpleDocTemplate(stream, pagesize=letter, rightMargin=0.7 * inch, leftMargin=0.7 * inch)
        styles = getSampleStyleSheet()
        story = [Paragraph("Resumely AI — ATS Analysis Report", styles["Title"]), Spacer(1, 16)]
        story += [Paragraph(f"<b>{analysis.filename}</b> · {analysis.role}", styles["Normal"]),
                  Paragraph(f"Overall ATS score: <b>{analysis.score}/100</b>", styles["Heading2"]), Spacer(1, 12)]
        story.append(Paragraph(f"Keywords found: {', '.join(result.get('found', [])) or 'None'}", styles["Normal"]))
        story.append(Paragraph(f"Missing keywords: {', '.join(result.get('missing', [])) or 'None'}", styles["Normal"]))
        story.append(Spacer(1, 12))
        story.append(Paragraph("Recommendations", styles["Heading2"]))
        for recommendation in result.get("recommendations", []):
            story.append(Paragraph(f"• {recommendation}", styles["Normal"]))
        document.build(story)
        stream.seek(0)
        return send_file(stream, as_attachment=True, download_name=f"{analysis.filename.rsplit('.', 1)[0]}-report.pdf", mimetype="application/pdf")
    except ImportError:
        from flask import make_response
        body = f"Resume Analyzer Report\n\n{analysis.filename}\nATS score: {analysis.score}/100\nRole: {analysis.role}"
        response = make_response(body)
        response.headers["Content-Disposition"] = "attachment; filename=resume-report.txt"
        return response
