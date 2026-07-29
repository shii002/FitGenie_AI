from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(age, gender, weight, bmi, calories, goal, diet, ai_plan):

    pdf = SimpleDocTemplate("Fitness_Report.pdf")
    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(Paragraph("<b>💪 FitGenie AI - Fitness Report</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    # User Details
    elements.append(Paragraph("<b>User Details</b>", styles["Heading2"]))
    elements.append(Paragraph(f"Age: {age}", styles["Normal"]))
    elements.append(Paragraph(f"Gender: {gender}", styles["Normal"]))
    elements.append(Paragraph(f"Weight: {weight} kg", styles["Normal"]))
    elements.append(Paragraph(f"BMI: {bmi:.2f}", styles["Normal"]))
    elements.append(Paragraph(f"Calories Burned: {calories:.0f} kcal", styles["Normal"]))
    elements.append(Paragraph(f"Fitness Goal: {goal}", styles["Normal"]))
    elements.append(Paragraph(f"Diet Preference: {diet}", styles["Normal"]))

    elements.append(Spacer(1, 20))

    # AI Plan
    elements.append(Paragraph("<b>AI Personalized Fitness Plan</b>", styles["Heading2"]))

    # Preserve line breaks
    for line in ai_plan.split("\n"):
        if line.strip():
            elements.append(Paragraph(line, styles["Normal"]))

    pdf.build(elements)