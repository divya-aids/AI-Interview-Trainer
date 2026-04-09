# answer_evaluation_module.py

import streamlit as st

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}
.review-box {
    background: rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 12px;
    margin-top: 12px;
    border-left: 5px solid #00f2fe;
}
.example-box {
    background: rgba(0,255,180,0.08);
    padding: 18px;
    border-radius: 12px;
    margin-top: 12px;
    border-left: 5px solid #4CAF50;
}
.answer-box {
    background: rgba(255,255,255,0.05);
    padding: 16px;
    border-radius: 10px;
    margin-top: 10px;
}
.recommend-box {
    background: rgba(255,215,0,0.08);
    padding: 16px;
    border-radius: 10px;
    margin-top: 12px;
    border-left: 5px solid #FFD700;
}
</style>
""", unsafe_allow_html=True)

# ---------------- QUESTION BANK ----------------
questions_bank = {
    "Python": ["What is Python?", "Explain list vs tuple", "What is a function?"],
    "Java": ["What is JVM?", "Explain OOP", "What is inheritance?"],
    "SQL": ["What is SQL?", "What is JOIN?", "What is normalization?"],
    "HR": ["Tell me about yourself", "Why should we hire you?"]
}

# ---------------- CATEGORY DETECTOR ----------------
def get_category(question):
    for category, questions in questions_bank.items():
        if question in questions:
            return category
    return "General"

# ---------------- ANALYSIS FUNCTION ----------------
def analyze_answer(user_answer, score):
    clean = user_answer.strip().lower()

    if clean == "":
        return (
            "⚠️ No Answer",
            "You did not provide an answer for this question. In an interview, even a simple attempt is important because it shows confidence and willingness to respond. Try answering with at least a definition and one explanation point."
        )

    if score <= 3:
        return (
            "🔴 Weak Answer",
            "Your answer is too short and lacks enough explanation. It gives only a partial idea of the concept and may not be enough in an interview. Try writing 3 to 4 lines with a clear definition and one practical use or example."
        )

    elif score <= 6:
        return (
            "🟡 Basic Answer",
            "Your answer gives the main idea, which is a good start. However, it needs more depth, better explanation, and a stronger structure to impress the interviewer. Add one example or real-world use to make it more effective."
        )

    else:
        return (
            "🟢 Good Answer",
            "Your answer is fairly well explained and shows good understanding of the concept. It is relevant and more interview-ready compared to a very basic response. To make it even stronger, keep it structured with definition, explanation, and example."
        )

# ---------------- RECOMMENDED QUESTIONS ----------------
def get_recommended_questions(current_question, score):
    category = get_category(current_question)
    all_questions = questions_bank.get(category, [])

    recommendations = [q for q in all_questions if q != current_question]

    if score <= 3:
        tip = "Since this answer was weak, practice these related basics:"
    elif score <= 6:
        tip = "To improve your understanding, try these related questions:"
    else:
        tip = "Good job! You can strengthen your preparation further with these questions:"

    return tip, recommendations

# ---------------- MAIN FUNCTION ----------------
def show_answer_evaluation():
    st.title("📝 Answer Evaluation Module")
    st.write("Review and analyze the answers you submitted in Interview Simulation.")

    if "answered_data" not in st.session_state or len(st.session_state.answered_data) == 0:
        st.warning("No interview answers found yet. Please complete some questions in the Interview Simulation module first.")
        return

    st.subheader("📋 Submitted Answers")

    question_list = [item["question"] for item in st.session_state.answered_data]
    selected_question = st.selectbox("Select a Question to Review", question_list)

    selected_data = next(item for item in st.session_state.answered_data if item["question"] == selected_question)

    st.markdown("### ❓ Question")
    st.write(selected_data["question"])

    st.markdown("### ✍ Your Submitted Answer")
    st.markdown(f"""
    <div class="answer-box">
        {selected_data['user_answer'] if selected_data['user_answer'].strip() else "No answer submitted."}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📌 Interview Feedback")
    st.info(selected_data["feedback"])

    quality, analysis = analyze_answer(selected_data["user_answer"], selected_data["score"])

    st.markdown("### 📊 Review")
    st.success(quality)

    st.markdown("### 🧠 Detailed Analysis")
    st.markdown(f"""
    <div class="review-box">
        {analysis}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🌟 Better Example Answer")
    st.markdown(f"""
    <div class="example-box">
        {selected_data["ideal_answer"]}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🚀 Quick Improvement Tip")

    if selected_data["score"] <= 3:
        st.warning("Try to answer in at least 3–4 lines with a definition and one example.")
    elif selected_data["score"] <= 6:
        st.info("Add one example or practical usage to make your answer stronger.")
    else:
        st.success("Good answer! Try to make it slightly more polished and structured.")

    st.markdown("### 📘 Best Answer Structure")
    st.success("Definition → Explanation → Example")

    # ---------------- RECOMMENDED QUESTIONS ----------------
    tip, recommendations = get_recommended_questions(
        selected_data["question"],
        selected_data["score"]
    )

    st.markdown("### 📌 Recommended Questions")
    st.markdown(f"""
    <div class="recommend-box">
        <b>{tip}</b>
    </div>
    """, unsafe_allow_html=True)

    if recommendations:
        for i, q in enumerate(recommendations, start=1):
            st.write(f"{i}. {q}")
    else:
        st.info("No more recommended questions available for this topic.")

    # ---------------- LEARN CONCEPT BUTTON ----------------
    st.markdown("---")
    if st.button("📘 Learn Concepts"):
        st.session_state.page = "learn_concepts"
        st.rerun()