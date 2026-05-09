# =========================================================
# 🎓 PROFESSIONAL AI STUDENT LEARNING ASSISTANT
# Gradio + Gemini API + Google Colab
# =========================================================

# Install Libraries
import tempfile
from PIL import Image
from google import genai
import gradio as gr
!pip install - q gradio google-genai pillow

# =========================================================
# Imports
# =========================================================


# =========================================================
# Gemini API Configuration
# =========================================================

API_KEY = "YOUR_GEMINI_API_KEY"

client = genai.Client(api_key=API_KEY)

# =========================================================
# Main AI Function
# =========================================================


def ai_student_assistant(
    image,
    user_question,
    feature_type,
    exam_days,
    study_goal
):

    if image is None:
        return "Please upload an image."

    # Save image temporarily
    temp = tempfile.NamedTemporaryFile(
        suffix=".jpg",
        delete=False
    )

    image.save(temp.name)

    # Upload image to Gemini
    uploaded_file = client.files.upload(
        file=temp.name
    )

    # =====================================================
    # FEATURE PROMPTS
    # =====================================================

    if feature_type == "📊 Diagram & Flowchart Explainer":

        prompt = f"""
        You are a professional AI Diagram and Flowchart Tutor.

        Analyze the uploaded image carefully.

        User Question:
        {user_question}

        Your Tasks:
        1. Detect all diagram components
        2. Explain workflow step-by-step
        3. Explain each component clearly
        4. Give advantages and disadvantages
        5. Give real-world applications
        6. Provide important exam points
        7. Use simple student-friendly language

        Format Output Properly:
        - Diagram Name
        - Components
        - Workflow
        - Explanation
        - Advantages
        - Disadvantages
        - Exam Tips
        """

    elif feature_type == "➗ Smart Math Problem Solver":

        prompt = f"""
        You are a professional AI Math Tutor.

        Analyze the uploaded math problem carefully.

        User Question:
        {user_question}

        Your Tasks:
        1. Detect equations and formulas
        2. Solve step-by-step
        3. Explain every step simply
        4. Mention formulas used
        5. Give shortcut tricks
        6. Give similar practice question
        7. Highlight common mistakes

        Format Output Properly:
        - Problem
        - Formula Used
        - Step-by-Step Solution
        - Final Answer
        - Shortcut Trick
        - Similar Practice Question
        """

    else:

        prompt = f"""
        You are a professional AI Study Planner.

        Analyze the uploaded syllabus/notes carefully.

        Student Goal:
        {study_goal}

        Number of Days Left:
        {exam_days}

        User Request:
        {user_question}

        Your Tasks:
        1. Extract subjects/topics
        2. Detect important concepts
        3. Identify difficult topics
        4. Create optimized daily study timetable
        5. Add revision schedule
        6. Suggest productivity tips
        7. Recommend weak-area focus

        Generate:
        - Daily Timetable
        - Topic Priority List
        - Revision Plan
        - Study Strategy
        - Productivity Tips

        Make timetable realistic and balanced.
        """

    # =====================================================
    # Generate AI Response
    # =====================================================

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[uploaded_file, prompt]
    )

    return response.text


# =========================================================
# SHOW/HIDE STUDY INPUTS
# =========================================================

def toggle_study_inputs(feature):

    if feature == "📅 AI Study Timetable Generator":
        return (
            gr.update(visible=True),
            gr.update(visible=True)
        )

    return (
        gr.update(visible=False),
        gr.update(visible=False)
    )

# =========================================================
# PROFESSIONAL UI DESIGN
# =========================================================


custom_css = """
body{
    background: #0f172a;
}

.gradio-container{
    font-family: 'Segoe UI';
}

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#2563eb;
    margin-bottom:10px;
}

.sub-title{
    text-align:center;
    font-size:18px;
    color:#cbd5e1;
    margin-bottom:25px;
}
"""

# =========================================================
# Gradio Application
# =========================================================

with gr.Blocks(
    css=custom_css,
    theme=gr.themes.Soft()
) as demo:

    # =====================================================
    # Header
    # =====================================================

    gr.Markdown("""
    <div class='main-title'>
    🎓 AI Student Learning Assistant
    </div>

    <div class='sub-title'>
    Smart Diagram Explainer • AI Math Solver • Study Planner
    </div>
    """)

    # =====================================================
    # Main Layout
    # =====================================================

    with gr.Row():

        # =================================================
        # LEFT PANEL
        # =================================================

        with gr.Column(scale=1):

            gr.Markdown("## 📥 Student Inputs")

            image_input = gr.Image(
                type="pil",
                label="📷 Upload Image",
                height=300,
                sources=["upload", "webcam"]
            )

            feature_selector = gr.Radio(
                [
                    "📊 Diagram & Flowchart Explainer",
                    "➗ Smart Math Problem Solver",
                    "📅 AI Study Timetable Generator"
                ],
                label="🧠 Select Feature",
                value="📊 Diagram & Flowchart Explainer"
            )

            user_question = gr.Textbox(
                label="✍ Ask Your Question",
                placeholder="Explain this OSI model diagram simply...",
                lines=4
            )

            # =============================================
            # Hidden Initially
            # =============================================

            exam_days = gr.Textbox(
                label="📆 Days Left for Exam",
                placeholder="Example: 15 Days",
                visible=False
            )

            study_goal = gr.Textbox(
                label="🎯 Study Goal",
                placeholder="Score above 90% in semester exams",
                visible=False
            )

            submit_btn = gr.Button(
                "🚀 Generate AI Response",
                variant="primary"
            )

        # =================================================
        # RIGHT PANEL
        # =================================================

        with gr.Column(scale=2):

            gr.Markdown("## 📘 AI Learning Results")

            with gr.Tabs():

                with gr.Tab("📊 AI Response"):

                    explanation_output = gr.Textbox(
                        lines=30,
                        label="Generated Response"
                    )

    # =====================================================
    # FEATURE CHANGE EVENT
    # =====================================================

    feature_selector.change(
        fn=toggle_study_inputs,
        inputs=feature_selector,
        outputs=[exam_days, study_goal]
    )

    # =====================================================
    # BUTTON CLICK EVENT
    # =====================================================

    submit_btn.click(
        fn=ai_student_assistant,
        inputs=[
            image_input,
            user_question,
            feature_selector,
            exam_days,
            study_goal
        ],
        outputs=explanation_output
    )

# =========================================================
# Launch App
# =========================================================

demo.launch(share=True)
