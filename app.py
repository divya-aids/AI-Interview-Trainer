# app.py

import streamlit as st
import json
import os
from concept_learning import show_concept_learning
from cheatsheet_module import show_cheatsheet_module
from practice_mode import show_practice_mode
from flowchart_module import show_flowchart_module
from interview_simulation_module import show_interview_module
from answer_evaluation_module import show_answer_evaluation
from feedback_module import show_feedback_module
from performance_dashboard import show_performance_dashboard
from resume_question_generator import show_resume_questions
from admin_module_advanced import show_admin_module_advanced

st.markdown("""
<style>

/* Primary Buttons */
.stButton>button {
    background: #21262d;   /* dark button */
    color: #E6EDF3;
    border: 1px solid #30363d;
    border-radius: 10px;
    padding: 12px 20px;
    font-size: 15px;
    font-weight: 500;
    transition: all 0.3s ease;
}

/* Hover Effect */
.stButton>button:hover {
    background: #30363d;
    color: #ffffff;
    border: 1px solid #58a6ff;
    transform: translateY(-3px);
    box-shadow: 0px 6px 18px rgba(88,166,255,0.35);
}

/* Click Effect */
.stButton>button:active {
    transform: scale(0.97);
}
            
/* Card Hover Effect */
.card {
    padding: 20px;
    border-radius: 10px;
    color: #E6EDF3;
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0px 8px 20px rgba(88,166,255,0.3);
}
            
/* Login/Register Card */
.auth-card {
    background: #161B22;
    padding: 30px;
    border-radius: 12px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
}

/* Input Box Styling */
.stTextInput > div > div > input {
    background-color: #0D1117;
    color: white;
    border: 1px solid #30363D;
    border-radius: 8px;
    padding: 10px;
    transition: 0.3s ease;
}

/* Glow effect on focus */
.stTextInput > div > div > input:focus {
    border: 1px solid #58A6FF;
    box-shadow: 0 0 10px rgba(88,166,255,0.6);
    outline: none;
}

/* Placeholder styling */
.stTextInput input::placeholder {
    color: #8B949E;
}

/* Page Background Gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0D1117, #161B22, #0D1117);
}

/* Glass Card */
.glass-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 30px;
    box-shadow: 0px 8px 32px rgba(0,0,0,0.5);
}

/* Title Styling */
.glass-title {
    color: #E6EDF3;
    text-align: center;
    margin-bottom: 20px;
}

/* Glow Inputs */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.05);
    color: white;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    padding: 10px;
    transition: 0.3s;
}

.stTextInput > div > div > input:focus {
    border: 1px solid #58A6FF;
    box-shadow: 0 0 12px rgba(88,166,255,0.6);
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #58A6FF, #1F6FEB);
    color: white;
    border-radius: 8px;
    border: none;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 10px rgba(88,166,255,0.6);
}            

</style>
""", unsafe_allow_html=True)

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Interview Trainer", page_icon="🤖", layout="wide")

USER_FILE = "users.json"

# ---------------- LOAD & SAVE ----------------
def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

users = load_users()

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

# ---------------- DASHBOARD ----------------
def show_dashboard():
    user_data = users[st.session_state.username]

    # ✅ FIXED VISIBLE TEXT (FOR DARK/LIGHT MODE)
    st.markdown(
    f"""
    <h1 style='
    text-align:center;
    color:#0E1117;
    background: linear-gradient(90deg,#8ecbff,#b6e0ff);
    padding:15px;
    border-radius:10px;
    font-weight:600;
    '>
    👋 Welcome {st.session_state.username}
    </h1>
    """,
    unsafe_allow_html=True
)

    st.markdown(
    "<h2 style='text-align:center; color:#E6EDF3; font-weight:800; letter-spacing:1px;'>🚀 Your AI Interview Dashboard</h2>",
    unsafe_allow_html=True
   )

    st.markdown("---")

    # 🌈 Colorful Cards (VISIBLE TEXT FIXED)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class = "card" style="background:#E3F2FD;padding:20px;border-radius:10px;color:#000;">
            <h4>💻 Skills</h4>
            <p>{user_data['skills']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        
        st.markdown(f"""
        <div class = "card" style="background:#E8F5E9;padding:20px;border-radius:10px;color:#000;">
            <h4>🎯 Interests</h4>
            <p>{user_data['interests']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class = "card" style="background:#FFF3E0;padding:20px;border-radius:10px;color:#000;">
            <h4>🎓 Target Role</h4>
            <p>{user_data['role']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 🚀 Feature Buttons
    st.markdown("### 🔥 Start Your Journey")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        if st.button("📘 Learn Concepts"):
            st.session_state.page = "learn_concepts"

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("📝 Answer Evaluation"):   # ✅ NEW BUTTON
            st.session_state.page = "answer_evaluation"


    with c2:
        if st.button("📝 Cheatsheets & Notes"):
            st.session_state.page = "cheatsheet"

        st.markdown("<br>", unsafe_allow_html=True)

        # ⭐ FEEDBACK BUTTON UNDER LEARN CONCEPTS
        if st.button("📊 Feedback & Suggestions"):
            st.session_state.page = "feedback"


    with c3:
        if st.button("🧠 Practice Mode"):
            st.session_state.page = "practice_mode"

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("📊 Performance Dashboard"):
            st.session_state.page = "performance"


    with c4:
        if st.button("🔄 Flowchart Visualization"):
            st.session_state.page = "flowchart"

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("📄 Resume Questions"):
            st.session_state.page = "resume_questions"

    with c5:
        if st.button("🎤 Interview Simulation"):
            st.session_state.page = "interview"

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🛠 Admin Dashboard"):
            st.session_state.page = "admin"

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)


    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

# ---------------- MAIN ----------------
if not st.session_state.logged_in:

    st.markdown(
        "<h1 style='text-align:center; color:#4CAF50;'>🤖 AI Interview Trainer</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align:center;'>Learn • Practice • Crack Interviews 🚀</p>",
        unsafe_allow_html=True
    )

    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("🔍 Navigation", menu)

    # ✅ CENTERED COMPACT LAYOUT
    col1, col2, col3 = st.columns([1,1,1])

    with col2:

        # ---------------- LOGIN ----------------
        if choice == "Login":
            st.markdown("### 🔐 Login")

            username = st.text_input("👤 Username")
            password = st.text_input("🔒 Password", type="password")

            if st.button("Login"):
                if username in users and users[username]["password"] == password:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success("Login Successful!")
                    st.rerun()
                else:
                    st.error("Invalid Credentials")

        # ---------------- REGISTER ----------------
        elif choice == "Register":
            st.markdown("### 📝 Register")

            with st.form("register_form"):
                username = st.text_input("👤 Username")
                password = st.text_input("🔒 Password", type="password")
                skills = st.text_input("💻 Skills")
                interests = st.text_input("🎯 Interests")

                role = st.selectbox(
                    "🎓 Target Role",
                    ["Software Engineer", "Data Analyst", "Web Developer", "AI/ML Engineer", "Cyber Security", "Other"]
                )

                submit = st.form_submit_button("Register")
                
                
                
            if submit:
                if username in users:
                    st.warning("User already exists!")
                else:
                    users[username] = {
                        "password": password,
                        "skills": skills,
                        "interests": interests,
                        "role": role
                    }
                    save_users(users)
                    st.success("Registered Successfully!")

# ---------------- AFTER LOGIN ----------------
else:
    if st.session_state.page == "dashboard":
        show_dashboard()
    elif st.session_state.page == "learn_concepts":
        show_concept_learning()
    elif st.session_state.page == "cheatsheet":
        show_cheatsheet_module()
    elif st.session_state.page == "practice_mode":
        show_practice_mode()
    elif st.session_state.page == "flowchart":
        show_flowchart_module()
    elif st.session_state.page == "interview":
        show_interview_module()
    elif st.session_state.page == "answer_evaluation":
        show_answer_evaluation()
    elif st.session_state.page == "feedback":
        show_feedback_module()
    elif st.session_state.page == "performance":
        show_performance_dashboard()
    elif st.session_state.page == "resume_questions":
        show_resume_questions()
    elif st.session_state.page == "admin":
        show_admin_module_advanced()