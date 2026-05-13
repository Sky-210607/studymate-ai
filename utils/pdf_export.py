from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)
from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(summary, keypoints, diagram_path):
    pdf_path = "outputs/generated_notes.pdf"

    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("Smart Notes AI", styles["Title"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Summary", styles["Heading2"]))
    story.append(Paragraph(summary, styles["BodyText"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Important Points", styles["Heading2"]))
    story.append(
        Paragraph(
            keypoints.replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )
    story.append(Spacer(1, 20))

    story.append(Paragraph("Diagram", styles["Heading2"]))
    story.append(Image(diagram_path, width=400, height=250))

    doc.build(story)

    return pdf_path