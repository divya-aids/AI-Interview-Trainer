# resume_question_generator.py

import streamlit as st
from PyPDF2 import PdfReader
import docx
import random

# ----------------- Skill-to-Questions Mapping (with Difficulty) -----------------
SKILL_QUESTIONS = {
    "Python": [
        {"question": "Explain the difference between list and tuple in Python.", "difficulty": "Beginner"},
        {"question": "What is a Python decorator and give an example?", "difficulty": "Intermediate"},
        {"question": "How do you manage memory in Python?", "difficulty": "Advanced"}
    ],
    "Data Analysis": [
        {"question": "Explain the importance of data cleaning.", "difficulty": "Beginner"},
        {"question": "How do you handle missing values in a dataset?", "difficulty": "Intermediate"},
        {"question": "What is the difference between variance and standard deviation?", "difficulty": "Advanced"}
    ],
    "Machine Learning": [
        {"question": "What is overfitting and how can you prevent it?", "difficulty": "Beginner"},
        {"question": "Explain the difference between supervised and unsupervised learning.", "difficulty": "Intermediate"},
        {"question": "How do you evaluate the performance of a model?", "difficulty": "Advanced"}
    ],
    "Web Development": [
        {"question": "What is the difference between GET and POST requests?", "difficulty": "Beginner"},
        {"question": "Explain how REST APIs work.", "difficulty": "Intermediate"},
        {"question": "What are cookies and sessions?", "difficulty": "Advanced"}
    ],
    "Java": [
        {"question": "Explain OOP concepts in Java.", "difficulty": "Beginner"},
        {"question": "What is JVM and how does it work?", "difficulty": "Intermediate"},
        {"question": "Difference between abstract class and interface?", "difficulty": "Advanced"}
    ],
    "SQL": [
        {"question": "Explain different types of joins.", "difficulty": "Beginner"},
        {"question": "How do you optimize SQL queries?", "difficulty": "Intermediate"},
        {"question": "Difference between primary key and foreign key?", "difficulty": "Advanced"}
    ],
    # Add more skills as needed
}

# ----------------- Resume Parsing -----------------
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + " "
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + " "
    return text

def find_skills_from_text(text):
    """Detect skills from the resume text using keyword matching."""
    detected_skills = []
    for skill in SKILL_QUESTIONS.keys():
        if skill.lower() in text.lower():
            detected_skills.append(skill)
    return detected_skills

def generate_questions(skills, difficulty=None):
    """
    Generate questions for detected skills.
    Optionally filter by difficulty.
    """
    questions = []
    for skill in skills:
        skill_qs = SKILL_QUESTIONS.get(skill, [])
        for q in skill_qs:
            if difficulty is None or q["difficulty"] == difficulty:
                questions.append(f"{q['question']}  ({q['difficulty']})")
    random.shuffle(questions)
    return questions

# ----------------- Streamlit UI -----------------
def show_resume_questions():
    st.title("📄 Resume-Based Question Generator")

    st.markdown("""
    Upload your resume (PDF or Word) and generate interview questions based on your skills.
    You can also add extra skills manually if some are missing.
    """)

    uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
    extra_skills_input = st.text_input("Add more skills (comma-separated, optional):")
    
    # Difficulty selection
    difficulty = st.selectbox("Select Difficulty (optional)", ["All", "Beginner", "Intermediate", "Advanced"])
    difficulty_filter = None if difficulty == "All" else difficulty

    if st.button("Generate Questions"):
        if uploaded_file is None and not extra_skills_input.strip():
            st.warning("Please upload a resume or add skills manually.")
            return
        
        text = ""
        if uploaded_file:
            if uploaded_file.type == "application/pdf":
                text = extract_text_from_pdf(uploaded_file)
            elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                text = extract_text_from_docx(uploaded_file)
            else:
                st.error("Unsupported file type!")
                return

        skills = find_skills_from_text(text)

        # Add extra skills manually
        if extra_skills_input:
            skills.extend([s.strip() for s in extra_skills_input.split(",")])
        
        # Remove duplicates
        skills = list(set(skills))

        if not skills:
            st.info("No recognized skills found. Try using common keywords like Python, SQL, Machine Learning.")
            return

        # ----------------- Display Skills -----------------
        st.markdown("### 🔹 Detected / Added Skills:")
        cols = st.columns(len(skills))
        for i, skill in enumerate(skills):
            with cols[i]:
                st.markdown(f"<div style='background:#58A6FF;color:white;padding:8px;border-radius:8px;text-align:center'>{skill}</div>", unsafe_allow_html=True)

        # ----------------- Generate & Display Questions -----------------
        questions = generate_questions(skills, difficulty_filter)

        if not questions:
            st.info("No questions found for the selected difficulty. Try 'All' or different skills.")
            return

        st.markdown("### 🔹 Generated Interview Questions:")
        for i, q in enumerate(questions, 1):
            st.write(f"{i}. {q}")

        # ----------------- Download Questions -----------------
        question_text = "\n".join([f"{i}. {q}" for i, q in enumerate(questions, 1)])
        st.download_button("💾 Download Questions", question_text, file_name="interview_questions.txt")

    # ----------------- Return to Dashboard -----------------
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🏠 Return to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()