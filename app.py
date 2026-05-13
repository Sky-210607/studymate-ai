import gradio as gr

from models.extractor import extract_text
from models.summarizer import summarize_text
from models.keypoints import extract_keypoints
from models.diagram_generator import generate_diagram
from utils.pdf_export import export_pdf


def process_file(file):
    # Step 1: extract text
    text = extract_text(file.name)

    # Step 2: summarize
    summary = summarize_text(text)

    # Step 3: extract keypoints
    keypoints = extract_keypoints(summary)

    # FIX: convert list -> nicely formatted string
    if isinstance(keypoints, list):
        formatted_points = "\n".join([f"• {point}" for point in keypoints])
    else:
        formatted_points = str(keypoints)

    # Step 4: generate diagram
    diagram_path = generate_diagram(keypoints)

    # Step 5: export pdf
    pdf_path = export_pdf(summary, formatted_points, diagram_path)

    return summary, formatted_points, diagram_path, pdf_path


with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 📚 Smart Notes AI
        Upload notes and generate:
        - Summaries
        - Important points
        - Diagrams
        - Downloadable PDF notes
        """
    )

    with gr.Row():
        file_input = gr.File(
            label="Upload Notes",
            file_types=[".pdf", ".txt", ".docx", ".pptx"]
        )

    submit_btn = gr.Button("Generate Notes", variant="primary")

    with gr.Row():
        summary_output = gr.Textbox(
            label="Summary",
            lines=15,
            max_lines=20
        )

        keypoints_output = gr.Textbox(
            label="Important Points",
            lines=15,
            max_lines=20
        )

    with gr.Row():
        diagram_output = gr.Image(label="Generated Diagram")
        pdf_output = gr.File(label="Download PDF")

    submit_btn.click(
        fn=process_file,
        inputs=file_input,
        outputs=[
            summary_output,
            keypoints_output,
            diagram_output,
            pdf_output
        ],
        show_progress=True
    )

demo.launch()