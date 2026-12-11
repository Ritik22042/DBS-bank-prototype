from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DBS Bank India - digibank Onboarding Prototype", layout="wide")

st.markdown("""
<style>
header[data-testid="stHeader"], footer, .stAppDeployButton { display: none !important; }
.block-container { padding: 0.25rem 0 0 0 !important; max-width: 100% !important; }
iframe { display: block !important; margin: 0 auto !important; border: none !important; }
</style>
""", unsafe_allow_html=True)

base_dir = Path(__file__).resolve().parent
html_file = base_dir / "index.html"
if not html_file.exists():
    html_file = base_dir / "dbs_digibank_onboarding_prototype.html"

html_code = html_file.read_text(encoding="utf-8")
components.html(html_code, height=820, scrolling=False)