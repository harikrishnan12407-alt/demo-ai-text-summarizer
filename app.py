import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.markdown("""
<style>
    .main {max-width: 900px; padding-top: 2rem;}
    .hero {
        padding: 26px;
        border-radius: 18px;
        background: linear-gradient(135deg, #182848, #4b6cb7);
        color: white;
        margin-bottom: 22px;
    }
    .hero h1 {margin: 0; font-size: 2.1rem;}
    .hero p {margin: 8px 0 0; color: #e8edff;}
    div.stButton > button {
        width: 100%; border-radius: 10px; font-weight: 600;
        padding: 0.65rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>📝 AI Text Content Summarizer</h1>
    <p>Turn long content into clear, easy-to-understand summaries using Groq AI.</p>
</div>
""", unsafe_allow_html=True)

if not GROQ_API_KEY or GROQ_API_KEY == "your_groq_api_key_here":
    st.warning("Add your Groq API key in the .env file before generating a summary.")

uploaded_file = st.file_uploader("Upload a text file (optional)", type=["txt"])

default_text = ""
if uploaded_file is not None:
    try:
        default_text = uploaded_file.read().decode("utf-8")
    except UnicodeDecodeError:
        st.error("This file is not a valid UTF-8 text file.")

content = st.text_area(
    "Paste your text here",
    value=default_text,
    height=260,
    placeholder="Paste an article, notes, paragraph, or any long text..."
)

col1, col2 = st.columns(2)
with col1:
    summary_style = st.selectbox(
        "Summary style",
        ["Simple", "Bullet points", "Detailed", "Short"]
    )
with col2:
    language = st.selectbox(
        "Output language",
        ["English", "Tamil", "Tanglish"]
    )

if st.button("✨ Summarize Text", type="primary"):
    if not content.strip():
        st.error("Please paste some text or upload a .txt file.")
    elif not GROQ_API_KEY or GROQ_API_KEY == "your_groq_api_key_here":
        st.error("Groq API key missing. Add it to .env and restart the app.")
    else:
        try:
            with st.spinner("AI is summarizing your content..."):
                client = Groq(api_key=GROQ_API_KEY)

                prompt = f"""
You are an expert text summarizer.
Summarize the content below accurately. Do not add facts that are not in the content.
Summary style: {summary_style}
Output language: {language}

CONTENT:
{content}
"""
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": "You create accurate, readable summaries."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3,
                    max_tokens=1800
                )

                summary = response.choices[0].message.content
                st.success("Summary generated!")
                st.subheader("📌 Your Summary")
                st.markdown(summary)
                st.download_button(
                    "⬇️ Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )
        except Exception as error:
            st.error(f"Something went wrong: {error}")
            st.info("Check your internet connection, Groq API key, and model availability.")

st.caption("Built with Python, Streamlit, and Groq API.")
