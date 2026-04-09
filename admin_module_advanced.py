# admin_module_advanced.py

import streamlit as st
import json
import os
import pandas as pd
import random

USER_FILE = "users.json"
QUESTION_FILE = "skill_questions.json"

# ---------------- Load & Save ----------------
def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

def load_questions():
    if os.path.exists(QUESTION_FILE):
        with open(QUESTION_FILE, "r") as f:
            return json.load(f)
    return {}

def save_questions(qs):
    with open(QUESTION_FILE, "w") as f:
        json.dump(qs, f, indent=4)

# ---------------- Admin Module ----------------
def show_admin_module_advanced():
    st.title("🛠 Advanced Admin Dashboard")

    users = load_users()
    questions = load_questions()

    # ---------------- Search / Filter Users ----------------
    st.markdown("### 🔍 Search / Filter Users")
    username_filter = st.text_input("Search by username")
    role_filter = st.selectbox("Filter by role", ["All"] + list({u["role"] for u in users.values()}))
    skill_filter = st.text_input("Filter by skill")

    filtered_users = {}
    for uname, data in users.items():
        if username_filter and username_filter.lower() not in uname.lower():
            continue
        if role_filter != "All" and data["role"] != role_filter:
            continue
        if skill_filter and skill_filter.lower() not in data["skills"].lower():
            continue
        filtered_users[uname] = data

    # ---------------- Display Users ----------------
    st.markdown("### 👥 Registered Users")
    if not filtered_users:
        st.info("No users found with the applied filters.")
    else:
        for username, data in filtered_users.items():
            st.markdown(f"#### User: {username}")
            col1, col2, col3, col4, col5 = st.columns([2,2,2,1,1])
            with col1:
                new_skills = st.text_input(f"Skills for {username}", value=data.get("skills",""), key=f"skills_{username}")
            with col2:
                new_interests = st.text_input(f"Interests for {username}", value=data.get("interests",""), key=f"interests_{username}")
            with col3:
                new_role = st.text_input(f"Role for {username}", value=data.get("role",""), key=f"role_{username}")
            with col4:
                if st.button(f"✅ Update {username}", key=f"update_{username}"):
                    users[username]["skills"] = new_skills
                    users[username]["interests"] = new_interests
                    users[username]["role"] = new_role
                    save_users(users)
                    st.success(f"{username}'s data updated successfully!")
                    st.session_state.page = st.session_state.page  # force rerun by changing session state

                    #st.experimental_rerun()
            with col5:
                if st.button(f"🗑 Delete {username}", key=f"delete_{username}"):
                    confirm = st.checkbox(f"Confirm deletion of {username}", key=f"confirm_{username}")
                    if confirm:
                        users.pop(username)
                        save_users(users)
                        st.success(f"{username} deleted successfully!")
                        st.session_state.page = st.session_state.page  # force rerun by changing session state

                        #st.experimental_rerun()

    st.markdown("---")

    # ---------------- Analytics ----------------
    st.markdown("### 📊 Analytics Dashboard")
    if users:
        roles = [u["role"] for u in users.values()]
        role_counts = pd.Series(roles).value_counts()
        st.bar_chart(role_counts)

        skills = []
        for u in users.values():
            skills.extend([s.strip() for s in u["skills"].split(",") if s])
        if skills:
            skill_counts = pd.Series(skills).value_counts()
            st.bar_chart(skill_counts)

        st.write(f"Total Users: {len(users)}")

    st.markdown("---")

    # ---------------- Question Bank Management ----------------
    st.markdown("### 📝 Question Bank Management")

    # Select skill to manage
    skill_list = list(questions.keys()) if questions else []
    skill_name = st.selectbox("Select Skill", ["Add New Skill"] + skill_list)
    
    if skill_name == "Add New Skill":
        new_skill = st.text_input("Enter new skill name")
        if st.button("➕ Add Skill"):
            if new_skill in questions:
                st.warning("Skill already exists!")
            else:
                questions[new_skill] = []
                save_questions(questions)
                st.success(f"Skill '{new_skill}' added!")
                st.session_state.page = st.session_state.page  # force rerun by changing session state

                #st.experimental_rerun()
    else:
        st.markdown(f"#### Manage Questions for {skill_name}")
        skill_qs = questions.get(skill_name, [])
        for idx, q in enumerate(skill_qs):
            col1, col2, col3 = st.columns([6,2,1])
            with col1:
                q_text = st.text_input(f"Question {idx+1}", value=q["question"], key=f"{skill_name}_{idx}_q")
                q_diff = st.selectbox("Difficulty", ["Beginner","Intermediate","Advanced"], index=["Beginner","Intermediate","Advanced"].index(q.get("difficulty","Beginner")), key=f"{skill_name}_{idx}_diff")
            with col2:
                if st.button(f"💾 Update {idx}", key=f"update_q_{skill_name}_{idx}"):
                    questions[skill_name][idx]["question"] = q_text
                    questions[skill_name][idx]["difficulty"] = q_diff
                    save_questions(questions)
                    st.success("Question updated!")
                    st.session_state.page = st.session_state.page  # force rerun by changing session state
                    #st.experimental_rerun()  # only if your version supports it
            with col3:
                if st.button(f"🗑 Delete {idx}", key=f"delete_q_{skill_name}_{idx}"):
                    questions[skill_name].pop(idx)
                    save_questions(questions)
                    st.success("Question deleted!")
                    st.session_state.page = st.session_state.page  # force rerun by changing session state
                    #st.experimental_rerun()  # only if your version supports it

        st.markdown("#### Add New Question")
        new_question = st.text_area("Question Text")
        new_question_diff = st.selectbox("Difficulty Level", ["Beginner","Intermediate","Advanced"], key="new_q_diff")
        if st.button("➕ Add Question"):
            if not new_question.strip():
                st.warning("Question text cannot be empty!")
            else:
                questions[skill_name].append({"question": new_question, "difficulty": new_question_diff})
                save_questions(questions)
                st.success("Question added!")
                st.session_state.page = st.session_state.page  # force rerun by changing session state
                #st.experimental_rerun()  # only if your version supports it

    st.markdown("---")

    # ---------------- Export Users ----------------
    if st.button("💾 Export All Users"):
        st.download_button("Download Users JSON", json.dumps(users, indent=4), file_name="all_users.json")

    # ---------------- Return to Dashboard ----------------
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🏠 Return to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()