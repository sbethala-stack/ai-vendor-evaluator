import os
import json
from flask import Flask, render_template, request, send_file
from dotenv import load_dotenv
from groq import Groq
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def evaluate_vendor(vendor_name, company_profile, industry, company_size):
    prompt = f"""
    You are a senior enterprise AI consultant specializing in European and Swiss markets.
    
    Evaluate the AI vendor "{vendor_name}" for the following company:
    - Company Profile: {company_profile}
    - Industry: {industry}
    - Company Size: {company_size}
    
    Score the vendor from 1-10 on exactly these 6 dimensions and provide reasoning:
    1. Data Sovereignty & Compliance
    2. Cost & Licensing
    3. Integration Complexity
    4. Vendor Lock-in Risk
    5. AI Capability Fit
    6. Swiss/EU Regulatory Alignment

    Return ONLY a JSON object in this exact format, no other text:
    {{
        "overall_summary": "2-3 sentence executive summary",
        "recommendation": "RECOMMENDED or NEUTRAL or NOT RECOMMENDED",
        "dimensions": [
            {{
                "name": "Data Sovereignty & Compliance",
                "score": 8,
                "reasoning": "explanation here"
            }},
            {{
                "name": "Cost & Licensing",
                "score": 7,
                "reasoning": "explanation here"
            }},
            {{
                "name": "Integration Complexity",
                "score": 6,
                "reasoning": "explanation here"
            }},
            {{
                "name": "Vendor Lock-in Risk",
                "score": 5,
                "reasoning": "explanation here"
            }},
            {{
                "name": "AI Capability Fit",
                "score": 8,
                "reasoning": "explanation here"
            }},
            {{
                "name": "Swiss/EU Regulatory Alignment",
                "score": 9,
                "reasoning": "explanation here"
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    text = response.choices[0].message.content.strip()

    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()

    return json.loads(text)

def generate_pdf(vendor_name, company_profile, industry, company_size, evaluation):
    filename = f"reports/{vendor_name.replace(' ', '_')}_evaluation.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4,
                           rightMargin=0.75*inch, leftMargin=0.75*inch,
                           topMargin=0.75*inch, bottomMargin=0.75*inch)

    styles = getSampleStyleSheet()
    story = []

    title_style = ParagraphStyle('Title', parent=styles['Title'],
                                fontSize=20, textColor=colors.HexColor('#1a1a2e'),
                                spaceAfter=6)
    story.append(Paragraph(f"AI Vendor Evaluation Report", title_style))
    story.append(Paragraph(f"{vendor_name}", ParagraphStyle('Sub', parent=styles['Normal'],
                          fontSize=14, textColor=colors.HexColor('#4a4a8a'), spaceAfter=4)))
    story.append(Spacer(1, 0.2*inch))

    detail_style = ParagraphStyle('Detail', parent=styles['Normal'], fontSize=10, spaceAfter=3)
    story.append(Paragraph(f"<b>Industry:</b> {industry}", detail_style))
    story.append(Paragraph(f"<b>Company Size:</b> {company_size}", detail_style))
    story.append(Paragraph(f"<b>Profile:</b> {company_profile}", detail_style))
    story.append(Spacer(1, 0.2*inch))

    rec = evaluation['recommendation']
    rec_color = {'RECOMMENDED': '#2ecc71', 'NEUTRAL': '#f39c12', 'NOT RECOMMENDED': '#e74c3c'}
    story.append(Paragraph(f"<b>Verdict: {rec}</b>",
                          ParagraphStyle('Rec', parent=styles['Normal'], fontSize=13,
                                        textColor=colors.HexColor(rec_color.get(rec, '#333333')),
                                        spaceAfter=6)))

    story.append(Paragraph("<b>Executive Summary</b>", ParagraphStyle('H2', parent=styles['Heading2'],
                          fontSize=12, textColor=colors.HexColor('#1a1a2e'), spaceAfter=4)))
    story.append(Paragraph(evaluation['overall_summary'], detail_style))
    story.append(Spacer(1, 0.2*inch))

    story.append(Paragraph("<b>Evaluation Scores</b>", ParagraphStyle('H2', parent=styles['Heading2'],
                          fontSize=12, textColor=colors.HexColor('#1a1a2e'), spaceAfter=4)))

    table_data = [["Dimension", "Score", "Reasoning"]]
    for dim in evaluation['dimensions']:
        table_data.append([
            Paragraph(dim['name'], detail_style),
            Paragraph(f"{dim['score']}/10", detail_style),
            Paragraph(dim['reasoning'], detail_style)
        ])

    table = Table(table_data, colWidths=[1.8*inch, 0.7*inch, 4.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a1a2e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f0f0'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.2*inch))

    story.append(Paragraph("Generated by AI Vendor Evaluator — Built for Swiss & European Enterprise Contexts",
                          ParagraphStyle('Footer', parent=styles['Normal'],
                                        fontSize=8, textColor=colors.grey)))

    doc.build(story)
    return filename

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/evaluate", methods=["POST"])
def evaluate():
    vendor_name = request.form.get("vendor_name")
    company_profile = request.form.get("company_profile")
    industry = request.form.get("industry")
    company_size = request.form.get("company_size")

    evaluation = evaluate_vendor(vendor_name, company_profile, industry, company_size)
    pdf_path = generate_pdf(vendor_name, company_profile, industry, company_size, evaluation)

    return send_file(pdf_path, as_attachment=True,
                    download_name=f"{vendor_name}_AI_Evaluation.pdf")

if __name__ == "__main__":
    app.run(debug=True)