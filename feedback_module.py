import streamlit as st

def show_feedback_module():
    # ---------------- TITLE ----------------
    st.markdown("<h1 style='text-align: center;'>📊 Interview Feedback & Smart Suggestions</h1>", unsafe_allow_html=True)
    
    # ---------------- CHECK SCORES ----------------
    if "scores" not in st.session_state or len(st.session_state.scores) == 0:
        st.warning("⚠ No interview data found.")
        return

    scores = st.session_state.scores
    times = st.session_state.times

    avg_score = sum(scores) / len(scores)
    avg_time = sum(times) / len(times)

    # ---------------- SCORE METER ----------------
    st.markdown("### 📊 Your Score Meter")
    st.progress(min(max(avg_score / 10, 0), 1))  # normalizing to 0-1
    st.write(f"**Average Score:** {avg_score:.2f}/10")

    # ---------------- SUMMARY ----------------
    st.markdown("### 📈 Performance Summary")
    st.info(f"⭐ Average Score: **{avg_score:.2f}/10**  \n⏱ Average Response Time: **{avg_time:.2f} sec**")

    # ---------------- AI FEEDBACK ----------------
    st.markdown("### 🧠 AI Feedback")
    if avg_score >= 8:
        feedback = (f"🌟 Excellent performance! Your score of {avg_score:.2f}/10 "
                    f"shows you are well-prepared. Your average response time of {avg_time:.2f} sec "
                    "indicates great pacing. Keep reinforcing your strengths and practicing consistently "
                    "to stay confident and ready for interviews.")
        st.success(feedback)
    elif avg_score >= 6:
        feedback = (f"👍 Good job! With a score of {avg_score:.2f}/10, you have solid understanding. "
                    f"Average response time: {avg_time:.2f} sec. Focus on adding examples, clarifying answers, "
                    "and practicing regularly. Consistency will help you excel!")
        st.info(feedback)
    elif avg_score >= 4:
        feedback = (f"⚠ Your performance is average. Score: {avg_score:.2f}/10, "
                    f"time: {avg_time:.2f} sec. Spend more time on core concepts, revise weak areas, "
                    "and practice daily to improve clarity and confidence.")
        st.warning(feedback)
    else:
        feedback = (f"❌ Needs more practice. Score: {avg_score:.2f}/10, time: {avg_time:.2f} sec. "
                    "Focus on fundamentals, solve questions daily, and practice answering clearly. "
                    "Consistent effort will bring improvement!")
        st.error(feedback)

    # ---------------- LEARNING SUGGESTIONS ----------------
    st.markdown("### 📚 Personalized Learning Suggestions")
    learning_tips = []
    if avg_score >= 8:
        learning_tips = [
            "💡 Keep practicing advanced examples to stay sharp",
            "💡 Mentor peers or explain concepts aloud to reinforce learning",
            "💡 Focus on polishing communication and confidence further"
        ]
    elif avg_score >= 6:
        learning_tips = [
            "💡 Add real-time examples in your answers",
            "💡 Revise topics where you feel less confident",
            "💡 Practice explaining concepts in your own words to improve clarity"
        ]
    elif avg_score >= 4:
        learning_tips = [
            "💡 Strengthen fundamentals and revise core concepts",
            "💡 Solve more questions in weak areas",
            "💡 Practice speaking answers aloud to improve confidence and clarity"
        ]
    else:
        learning_tips = [
            "💡 Focus on revising basics and understanding core concepts",
            "💡 Solve questions daily to build confidence",
            "💡 Take time to understand each topic before memorizing answers"
        ]
    for tip in learning_tips:
        st.write(tip)

    # ---------------- SKILL IMPORTANCE ----------------
    st.markdown("### 💼 Why Your Skills Matter")
    st.info("""
Your technical skills and communication are key factors that companies evaluate during placements.

✅ Strong concepts + clear explanation = higher chances of selection

Companies look for:
- Problem-solving ability  
- Clear communication  
- Confidence  
- Practical understanding

By practicing consistently and improving skills, you are building exactly what companies need.
""")

    # ---------------- MOTIVATION ----------------
    st.markdown("### 🌟 Motivation Booster")
    if avg_score >= 8:
        motivation = ("🚀 Amazing work! You are on the right track.\n\n"
                      "Keep practicing consistently and refining your skills. Every step you take solidifies your confidence "
                      "and prepares you for interviews. Your dream placement is within reach!")
        st.success(motivation)
    elif avg_score >= 6:
        motivation = ("🚀 Great effort! You are progressing well.\n\n"
                      "Focus on improving weaker areas and adding examples. Daily practice will significantly boost your confidence. "
                      "You are capable of cracking great companies!")
        st.info(motivation)
    elif avg_score >= 4:
        motivation = ("🚀 You are making progress, keep going!\n\n"
                      "Strengthen fundamentals, practice regularly, and learn from mistakes. Each session brings you closer to interview readiness!")
        st.warning(motivation)
    else:
        motivation = ("🚀 Don't be discouraged! Every expert started somewhere.\n\n"
                      "Focus on basics, practice daily, and review topics patiently. Small, consistent steps will lead to steady improvement. "
                      "Believe in yourself!")
        st.error(motivation)

    # ---------------- FINAL SUGGESTIONS ----------------
    st.markdown("### 💡 Final Adaptive Suggestions")
    suggestions = []
    if avg_score < 8:
        suggestions.append("✔ Add real-time examples in answers")
    if avg_score < 6:
        suggestions.append("✔ Strengthen your fundamentals")
    if avg_time < 5:
        suggestions.append("✔ Take time to explain clearly; slow down your answers")
    if avg_time > 20:
        suggestions.append("✔ Try to be more concise in explanations")
    if not suggestions:
        suggestions.append("✔ Maintain your current performance and consistency")

    for s in suggestions:
        st.write(s)

    st.markdown("---")

    if st.button("🏠 Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()