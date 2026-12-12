import streamlit as st
from groq import Groq

# -----------------------------
# GROQ CONFIGURATION
# -----------------------------
MODEL_NAME = "llama-3.3-70b-versatile"
MAX_INPUT_CHARACTERS = 12000


def translate_to_urdu(text: str) -> str:
    if not text or not text.strip():
        return "Please enter some English text."

    if len(text) > MAX_INPUT_CHARACTERS:
        return f"Please enter text shorter than {MAX_INPUT_CHARACTERS:,} characters."

    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Groq API key is missing. Add GROQ_API_KEY in "
            "Streamlit Cloud → App settings → Secrets."
        )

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
1. Use Urdu script only; do not use Roman Urdu.
2. Preserve the original meaning, names, and numbers.
3. Use correct Urdu grammar.
4. Maintain the original tone and paragraph formatting.
5. Do not add explanations.
6. Return only the Urdu translation.
""".strip(),
            },
            {"role": "user", "content": text},
        ],
        temperature=0.2,
        max_completion_tokens=4096,
    )

    result = response.choices[0].message.content
    return result.strip() if result else "No translation returned."


# -----------------------------
# STREAMLIT USER INTERFACE
# -----------------------------
st.set_page_config(
    page_title="English to Urdu AI Translator",
    page_icon="🌐",
    layout="centered",
)

st.markdown(
    """
    <style>
    .main .block-container {
        max-width: 1000px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    textarea[aria-label="Urdu Translation"] {
        direction: rtl !important;
        text-align: right !important;
        font-size: 20px !important;
        line-height: 1.9 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌐 English to Urdu AI Translator")
st.write("Translate English text into natural Urdu using Groq AI.")

if "urdu_translation" not in st.session_state:
    st.session_state.urdu_translation = ""

english_text = st.text_area(
    "English Input",
    placeholder="Enter English text here...",
    height=220,
    max_chars=MAX_INPUT_CHARACTERS,
    key="english_input",
)

translate_col, clear_col = st.columns([2, 1])

with translate_col:
    translate_clicked = st.button(
        "🌐 Translate into Urdu",
        type="primary",
        use_container_width=True,
    )

with clear_col:
    clear_clicked = st.button("🗑️ Clear", use_container_width=True)

if clear_clicked:
    st.session_state.urdu_translation = ""
    st.session_state.english_input = ""
    st.rerun()

if translate_clicked:
    if not english_text.strip():
        st.warning("Please enter some English text first.")
    else:
        with st.spinner("Translating... Please wait."):
            try:
                st.session_state.urdu_translation = translate_to_urdu(english_text)
            except Exception as error:
                st.session_state.urdu_translation = ""
                st.error(f"Translation failed: {error}")

st.subheader("اردو ترجمہ")
st.text_area(
    "Urdu Translation",
    value=st.session_state.urdu_translation,
    height=250,
    disabled=True,
    label_visibility="collapsed",
)

st.caption("Powered by Groq API • English → Urdu")

with st.expander("📝 Try an example"):
    examples = [
        "Artificial intelligence is changing the way people work and communicate.",
        "Education is the most powerful weapon which you can use to change the world.",
        "Pakistan is a beautiful country with a rich culture and history.",
        "Technology has made communication faster and easier.",
    ]
    for index, example in enumerate(examples):
        if st.button(example, key=f"example_{index}"):
            st.session_state.english_input = example
            st.rerun()
