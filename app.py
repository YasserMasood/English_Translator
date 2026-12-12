
import os
import gradio as gr
from groq import Groq

# GROQ CONFIGURATION
MODEL_NAME = "llama-3.3-70b-versatile"


# TRANSLATION FUNCTION
def translate_to_urdu(text):

    if not text or not text.strip():
        return "Please enter some English text."

    if len(text) > 12000:
        return "Please enter text shorter than 12,000 characters."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Error: Groq API key is missing."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
You are a professional English-to-Urdu translator.

Translate English text into accurate, natural Urdu.

Rules:
1. Use Urdu script only.
2. Do not use Roman Urdu.
3. Preserve original meaning.
4. Use correct Urdu grammar.
5. Preserve names and numbers.
6. Maintain the original tone.
7. Preserve paragraph formatting.
8. Do not add explanations.
9. Return only the Urdu translation.
"""
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0.2,
            max_completion_tokens=4096
        )

        result = response.choices[0].message.content

        return result.strip() if result else "No translation returned."

    except Exception as e:
        return f"Translation Error: {str(e)}"


# CLEAR FUNCTION
def clear_fields():
    return "", ""


# CUSTOM CSS
custom_css = """
.urdu-output textarea {
    direction: rtl !important;
    text-align: right !important;
    font-size: 21px !important;
    line-height: 2 !important;
}

.gradio-container {
    max-width: 1100px !important;
    margin: auto !important;
}
"""


# GRADIO APPLICATION
with gr.Blocks(title="English to Urdu AI Translator") as demo:

    gr.Markdown(
        """
        # 🌐 English to Urdu AI Translator

        ### Translate English text into natural Urdu using Groq AI.

        Enter your English text below.
        """
    )

    with gr.Row():

        with gr.Column():

            english_input = gr.Textbox(
                label="English Input",
                placeholder="Enter English text here...",
                lines=10,
                max_lines=20
            )

            translate_btn = gr.Button(
                "🌐 Translate into Urdu",
                variant="primary"
            )

            clear_btn = gr.Button("🗑️ Clear")

        with gr.Column():

            urdu_output = gr.Textbox(
                label="اردو ترجمہ",
                placeholder="اردو ترجمہ یہاں ظاہر ہوگا...",
                lines=10,
                max_lines=20,
                rtl=True,
                interactive=False,
                elem_classes=["urdu-output"]
            )

    gr.Markdown("### 📝 Try an example")

    gr.Examples(
        examples=[
            ["Artificial intelligence is changing the way people work and communicate."],
            ["Education is the most powerful weapon which you can use to change the world."],
            ["Pakistan is a beautiful country with a rich culture and history."],
            ["Technology has made communication faster and easier."]
        ],
        inputs=english_input
    )

    translate_btn.click(
        fn=translate_to_urdu,
        inputs=english_input,
        outputs=urdu_output
    )

    english_input.submit(
        fn=translate_to_urdu,
        inputs=english_input,
        outputs=urdu_output
    )

    clear_btn.click(
        fn=clear_fields,
        inputs=[],
        outputs=[english_input, urdu_output]
    )

    gr.Markdown(
        """
        ---
        **Powered by Groq API and Gradio**

        English → Urdu Translation
        """
    )


# LAUNCH
if __name__ == "__main__":
    demo.launch(
        theme=gr.themes.Soft(),
        css=custom_css
    )
