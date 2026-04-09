import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page Configuration
st.set_page_config(
    page_title="SummarizeAI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
def local_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    /* Global styles and Background */
    .stApp {
        background: radial-gradient(circle at top left, #0f172a 0%, #1e1b4b 50%, #020617 100%);
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }

    /* Hide Streamlit Header and Footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    
    /* Adjust main block padding */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        max-width: 1000px !important;
    }

    /* Custom Title and Subtitle */
    .title-container {
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .title-text {
        font-size: 4rem !important;
        font-weight: 800 !important;
        background: linear-gradient(to right, #818cf8, #c084fc, #22d3ee);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
    }

    .subtitle-text {
        color: #94a3b8;
        font-size: 1.25rem;
        margin-top: -10px;
        margin-bottom: 2rem;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.95);
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Text Area Styling */
    .stTextArea textarea {
        background-color: rgba(30, 41, 59, 0.5) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #f8fafc !important;
        font-size: 1.1rem !important;
        padding: 1.5rem !important;
        transition: border 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border: 1px solid #818cf8 !important;
        box-shadow: 0 0 0 1px #818cf8 !important;
    }

    /* Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%);
        color: white !important;
        border: none !important;
        padding: 0.8rem 2rem !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 10px 15px -3px rgba(99, 102, 241, 0.3) !important;
        margin-top: 1rem !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 20px 25px -5px rgba(99, 102, 241, 0.4) !important;
        background: linear-gradient(90deg, #4f46e5 0%, #9333ea 100%);
    }

    /* Results Container (Manual Card) */
    .result-section {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-top: 3rem;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3);
    }

    /* Tags/Badges */
    .badge-container {
        display: flex;
        gap: 10px;
        margin-bottom: 1.5rem;
    }
    
    .badge {
        padding: 6px 16px;
        border-radius: 100px;
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .tone-badge {
        background: rgba(99, 102, 241, 0.15);
        color: #a5b4fc;
        border: 1px solid rgba(99, 102, 241, 0.3);
    }

    .time-badge {
        background: rgba(34, 211, 238, 0.15);
        color: #67e8f9;
        border: 1px solid rgba(34, 211, 238, 0.3);
    }
    
    h2, h3 {
        color: #f1f5f9 !important;
        font-weight: 700 !important;
    }

    /* List items in Takeaways */
    .takeaway-list {
        list-style: none;
        padding-left: 0;
    }
    
    .takeaway-item {
        position: relative;
        padding-left: 1.5rem;
        margin-bottom: 0.75rem;
        color: #cbd5e1;
    }
    
    .takeaway-item::before {
        content: "✦";
        position: absolute;
        left: 0;
        color: #a855f7;
    }

    </style>
    """, unsafe_allow_html=True)

local_css()

# Sidebar Content
with st.sidebar:
    st.image("assets/logo.png", width=120)
    st.markdown("<h2 style='margin-bottom: 20px;'>Control Panel</h2>", unsafe_allow_html=True)
    
    st.markdown("### 🧩 Model Configuration")
    model_choice = st.selectbox("Intelligence Engine", ["openai/gpt-oss-120b", "llama3-70b-8192", "mixtral-8x7b-32768"], index=0, label_visibility="collapsed")
    
    st.markdown("### 🌡️ Temperature")
    temp = st.slider("Creativity Level", 0.0, 1.0, 0.3, 0.1, label_visibility="collapsed")
    
    st.markdown("---")
    st.markdown("### 📖 Guide")
    st.info("Simply insert your text in the workspace. Our AI will analyze the structure, extract key insights, and generate a concise summary tailored to your settings.")

# Main Application Content
st.markdown("""
<div class="title-container">
    <h1 class="title-text">SummarizeAI</h1>
    <p class="subtitle-text">Precision summarization for modern content</p>
</div>
""", unsafe_allow_html=True)

# Input Workspace
user_input = st.text_area(
    "Input Content", 
    height=300, 
    placeholder="Enter the text you'd like to distill...", 
    label_visibility="collapsed"
)

# Centered Action Button
_, col_btn, _ = st.columns([1, 1, 1])
with col_btn:
    submit_btn = st.button("🚀 Distill Now")

if submit_btn:
    if not user_input.strip():
        st.toast("⚠️ Please provide some text first", icon="❗")
    else:
        with st.spinner("✨ Synthesizing key insights..."):
            prompt = f"""
            Synthesize the following content into a professional executive summary.
            
            STRICT JSON format:
            {{
              "summary": "3-5 high-impact sentences",
              "key_points": ["Insight 1", "Insight 2", "Insight 3", "Insight 4"],
              "tone": "tone name",
              "reading_time": "e.g. 5 seconds"
            }}

            Content:
            {user_input}
            """

            try:
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=temp,
                )

                output_text = response.choices[0].message.content
                
                try:
                    data = json.loads(output_text)
                    
                    # Result Display
                    st.markdown(f"""
                    <div class="result-section">
                        <div class="badge-container">
                            <div class="badge tone-badge">Tone: {data.get("tone", "N/A")}</div>
                            <div class="badge time-badge">Time: {data.get("reading_time", "N/A")}</div>
                        </div>
                        <h3 style="margin-top: 0;">📝 Executive Summary</h3>
                        <p style="color: #e2e8f0; line-height: 1.6; font-size: 1.1rem;">{data.get("summary", "")}</p>
                        <h3 style="margin-top: 2rem;">💡 Key Takeaways</h3>
                        <div class="takeaway-list">
                            {"".join([f'<div class="takeaway-item">{p}</div>' for p in data.get("key_points", [])])}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    with st.expander("🛠️ Technical Metadata"):
                        st.json(data)

                except Exception:
                    st.error("Protocol Error: Output could not be structured. Raw content follows:")
                    st.code(output_text)

            except Exception as e:
                st.error(f"System Error: {str(e)}")
