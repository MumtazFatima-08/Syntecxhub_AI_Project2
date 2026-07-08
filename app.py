import streamlit as st
import config
from data_processor import clean_text
from model_engine import analyze_sentiment

# --- MODERN DARK TECH THEME COLORS (Hardcoded to bypass cache errors) ---
BG_DARK = "#0F172A"       
CARD_DARK = "#1E293B"     
TEXT_LIGHT = "#F8FAFC"    
ACCENT_CYAN = "#06B6D4"   

st.markdown(f"""
    <style>
    .stApp {{
        background-color: {BG_DARK};
    }}
    h1 {{
        color: {TEXT_LIGHT} !important;
        font-family: 'Inter', sans-serif;
        text-align: center;
        font-weight: 800;
    }}
    .metric-card {{
        background-color: {CARD_DARK};
        padding: 20px;
        border-radius: 12px;
        border: 1px solid {ACCENT_CYAN};
        text-align: center;
        margin-bottom: 25px;
    }}
    .pos-card {{
        background-color: rgba(16, 185, 129, 0.1);
        color: #10B981;
        padding: 20px;
        border-radius: 12px;
        font-weight: bold;
        text-align: center;
        font-size: 20px;
        border: 1px solid #10B981;
    }}
    .neg-card {{
        background-color: rgba(239, 68, 68, 0.1);
        color: #EF4444;
        padding: 20px;
        border-radius: 12px;
        font-weight: bold;
        text-align: center;
        font-size: 20px;
        border: 1px solid #EF4444;
    }}
    label, p, .stMarkdown, h3 {{
        color: {TEXT_LIGHT} !important;
    }}
    .stButton>button {{
        background-color: {ACCENT_CYAN} !important;
        color: #0F172A !important;
        font-weight: bold !important;
        border-radius: 8px;
        border: none;
        width: 100%;
        transition: 0.3s;
    }}
    .stButton>button:hover {{
        box-shadow: 0px 0px 15px {ACCENT_CYAN};
    }}
    </style>
""", unsafe_allow_html=True)

st.title("Sentiment AI Dashboard 📊")
st.markdown("<p style='text-align: center; color: #94A3B8; font-weight: 500;'>Enterprise Review Text Classification Engine</p>", unsafe_allow_html=True)

# Metrics Display (Still using config for just these two strings)
st.markdown(f"""
<div class="metric-card">
    <span style="color: #94A3B8; font-weight: bold; letter-spacing: 1px;">PRODUCTION MODEL STATUS</span><br><br>
    <span style="font-size: 22px; color: {TEXT_LIGHT}; font-weight: bold;">Accuracy: {config.MODEL_ACCURACY} &nbsp;|&nbsp; F1-Score: {config.MODEL_F1}</span>
</div>
""", unsafe_allow_html=True)

# Input Section
st.subheader("Input Text Analysis")
user_review = st.text_area("", placeholder="Paste your movie review or client feedback here...", label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("EXECUTE ANALYSIS RUN") and user_review:
    # 1. Preprocess raw text
    processed_text = clean_text(user_review)
    
    # 2. Run analysis
    is_positive = analyze_sentiment(processed_text)
    
    st.markdown("### LOG RESULT:")
    if is_positive:
        st.markdown('<div class="pos-card">✓ ANALYSIS SUCCESS: POSITIVE SENTIMENT MATCHED</div>', unsafe_allow_html=True)
        st.balloons()
    else:
        st.markdown('<div class="neg-card">✗ ANALYSIS SUCCESS: NEGATIVE SENTIMENT MATCHED</div>', unsafe_allow_html=True)