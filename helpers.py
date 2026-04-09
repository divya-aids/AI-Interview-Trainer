# helpers.py
import streamlit as st
from pathlib import Path
from urllib.parse import quote

def show_pdf_link(file_path):
    """
    Display PDF as a clickable link (opens in a new tab).
    
    Args:
        file_path (str or Path): Path to the PDF file
    """
    file_path = Path(file_path)
    if not file_path.exists():
        st.error(f"PDF not found: {file_path}")
        return
    
    # Encode filename for URL
    url_path = quote(str(file_path).replace("\\", "/"))
    # Display clickable link
    st.markdown(f"[📄 {file_path.name}](/{url_path})", unsafe_allow_html=True)