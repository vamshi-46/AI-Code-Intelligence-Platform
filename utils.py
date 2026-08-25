import re

from fpdf import FPDF



def extract_score(text):

    matches = re.findall(r'(\d+)/10', text)

    if matches:

        scores = [int(score) for score in matches]

        average = sum(scores) / len(scores)

        return round(average, 1)

    return 7.5



def calculate_overall_score(results):

    scores = []

    for value in results.values():

        if isinstance(value, str):

            score = extract_score(value)

            scores.append(score)

    if not scores:
        return 7.5

    overall = sum(scores) / len(scores)

    return round(overall, 1)



def determine_severity(overall_score):

    if overall_score >= 8.5:
        return "LOW"

    elif overall_score >= 6.5:
        return "MEDIUM"

    return "HIGH"



def clean_text(text):

    text = text.replace("```", "")

    return text.strip()



def generate_pdf_report(results, language, overall_score, severity):

    pdf = FPDF()

    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.add_page()

    pdf.set_font("Arial", "B", 20)

    pdf.cell(200, 10, "AI Engineering Analysis Report", ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", "", 12)

    pdf.cell(200, 10, f"Programming Language: {language}", ln=True)

    pdf.cell(200, 10, f"Overall Score: {overall_score}/10", ln=True)

    pdf.cell(200, 10, f"Risk Severity: {severity}", ln=True)

    pdf.ln(10)



    sections = {
        "Executive Summary": results["executive_summary"],
        "Review Analysis": results["review"],
        "Optimization Analysis": results["optimization"],
        "Security Analysis": results["security"],
        "Debug Analysis": results["debug"]
    }



    for title, content in sections.items():

        pdf.set_font("Arial", "B", 15)

        pdf.multi_cell(0, 10, title)

        pdf.ln(2)

        pdf.set_font("Arial", "", 11)

        clean_content = clean_text(content)

        pdf.multi_cell(0, 7, clean_content)

        pdf.ln(8)



    report_path = "AI_Engineering_Report.pdf"

    pdf.output(report_path)

    return report_path