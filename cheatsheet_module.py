# cheatsheet_module.py

import streamlit as st
from pathlib import Path

# ------------------ HELPER FUNCTION ------------------
def show_pdf_link(file_path):
    """Display a PDF as a clickable link that opens in browser or download prompt."""
    file_path = Path(file_path)
    if not file_path.exists():
        st.error(f"PDF not found: {file_path}")
        return
    
    with open(file_path, "rb") as f:
        pdf_bytes = f.read()
        st.download_button(
            label=f"📄 {file_path.name}",
            data=pdf_bytes,
            file_name=file_path.name,
            mime="application/pdf"
        )

# ------------------ CHEATSHEET MODULE ------------------
def show_cheatsheet_module():
    st.title("📚 Cheatsheets & Notes")
    st.markdown("---")

    # ---------- PDF SECTION ----------
    st.subheader("📄 PDFs")
    st.info("Click the name to open the PDF in your browser or download it.")

    pdfs = [
        r"cheatsheets\Algorithm notes for professionals.pdf",
        r"cheatsheets\100 python interview questions.pdf",
        r"cheatsheets\Dbms interview questions.pdf",
        r"cheatsheets\DSA Handwritten guide.pdf",
        r"cheatsheets\Full SQL Notes.pdf",
        r"cheatsheets\PYTHON PROGRAMMING.pdf",
        r"cheatsheets\SQL.pdf"
    ]

    # Arrange PDFs row-wise, 2 per row
    cols_per_row = 2
    for i in range(0, len(pdfs), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, pdf_file in enumerate(pdfs[i:i+cols_per_row]):
            with cols[j]:
                show_pdf_link(pdf_file)

    st.markdown("---")

    # ---------- LINKS SECTION ----------
    st.subheader("🌐 Useful Links")

    resources = {
        "Python": [
            ("Python Official Docs", "https://docs.python.org/3/"),
            ("W3Schools Python", "https://www.w3schools.com/python/"),
            ("GeeksforGeeks Python", "https://www.geeksforgeeks.org/python-programming-language/")
        ],
        "Java": [
            ("Java Official Docs", "https://docs.oracle.com/en/java/"),
            ("W3Schools Java", "https://www.w3schools.com/java/"),
            ("GeeksforGeeks Java", "https://www.geeksforgeeks.org/java/")
        ],
        "SQL": [
            ("SQL Tutorial", "https://www.w3schools.com/sql/"),
            ("GeeksforGeeks SQL", "https://www.geeksforgeeks.org/sql-tutorial/")
        ]
    }

    for lang, links in resources.items():
        st.markdown(f"**{lang} Resources:**")
        for name, link in links:
            st.markdown(f"- [{name}]({link})")
        st.markdown("")  # extra space after each section

    st.markdown("---")

    # ---------- RETURN BUTTON ----------
    if st.button("🏠 Return to Dashboard"):
        st.session_state.page = "dashboard"