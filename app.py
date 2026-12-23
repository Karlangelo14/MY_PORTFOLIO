import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Karl Angelo Campilan | Portfolio", page_icon="🎨", layout="wide", initial_sidebar_state="collapsed")

# Hide Streamlit's surrounding UI so the original portfolio is the page users see.
st.markdown("""
<style>
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stHeader"] {visibility: hidden; height: 0;}
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {background: #11110f;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: 0 !important; display: block;}
</style>
""", unsafe_allow_html=True)

html_path = Path(__file__).parent / "portfolio.html"
html = html_path.read_text(encoding="utf-8")

# Render the original HTML/CSS/JavaScript inside Streamlit. This keeps its layout,
# typography, colors, navigation, responsive rules, SVG hero and project filtering.
components.html(html, height=3000, scrolling=True)
