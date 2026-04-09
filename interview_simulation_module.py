# interview_simulation_module.py

import streamlit as st
import random
import time
import speech_recognition as sr
import threading
import matplotlib.pyplot as plt

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}
.speaking {
    font-size: 20px;
    color: #00f2fe;
    animation: blink 1s infinite;
}
@keyframes blink {
    0% {opacity: 0.3;}
    50% {opacity: 1;}
    100% {opacity: 0.3;}
}
</style>
""", unsafe_allow_html=True)

# ---------------- QUESTIONS ----------------
questions_bank = {
    "Python": ["What is Python?", "Explain list vs tuple", "What is a function?"],
    "Java": ["What is JVM?", "Explain OOP", "What is inheritance?"],
    "SQL": ["What is SQL?", "What is JOIN?", "What is normalization?"],
    "HR": ["Tell me about yourself", "Why should we hire you?"]
}

follow_ups = [
    "Give an example",
    "Explain more clearly",
    "Where is this used?",
    "Advantages?"
]

# ---------------- MODEL ANSWERS ----------------
model_answers = {
    "What is Python?": "Python is a high-level, interpreted programming language known for its simplicity and readability. It is widely used in web development, data science, AI, and automation.",
    "Explain list vs tuple": "Lists are mutable while tuples are immutable. Lists use square brackets whereas tuples use parentheses.",
    "What is a function?": "A function is a reusable block of code that performs a specific task and helps reduce repetition.",
    "What is JVM?": "JVM stands for Java Virtual Machine. It runs Java bytecode and enables platform independence.",
    "Explain OOP": "OOP is a programming paradigm based on objects and classes including encapsulation, inheritance, polymorphism, and abstraction.",
    "What is inheritance?": "Inheritance is an OOP concept where one class acquires the properties and methods of another class. It helps in code reusability.",
    "What is SQL?": "SQL is used to manage and manipulate relational databases.",
    "What is JOIN?": "JOIN is used in SQL to combine rows from two or more tables based on a related column.",
    "What is normalization?": "Normalization is the process of organizing data in a database to reduce redundancy and improve data integrity.",
    "Tell me about yourself": "I am a motivated student passionate about programming and problem-solving, currently improving my skills in Java and Python.",
    "Why should we hire you?": "I am a quick learner, hardworking, and passionate about technology, ready to contribute effectively."
}

# ---------------- EVALUATION ----------------
def evaluate(ans):
    clean = ans.strip().lower()

    if clean == "":
        return 0, "No answer provided"

    if len(clean) < 10:
        return 3, "Answer too short. Try to elaborate."

    if "example" in clean:
        return 8, "Good answer with example. Well explained."

    if "definition" in clean or "is" in clean:
        return 6, "Basic answer. Try adding examples or real use cases."

    return 5, "Average answer. Can be improved."

# ---------------- VOICE ----------------
def start_listening():
    r = sr.Recognizer()
    stop_flag = {"stop": False}
    text_output = {"text": ""}

    def listen():
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
            while not stop_flag["stop"]:
                try:
                    audio = r.listen(source, timeout=2, phrase_time_limit=4)
                    text_output["text"] += " " + r.recognize_google(audio)
                except:
                    pass

    thread = threading.Thread(target=listen)
    thread.start()
    return stop_flag, thread, text_output

# ---------------- MAIN ----------------
def show_interview_module():

    st.title("🎤 AI Interview Simulator")

    category = st.selectbox("Select Category", ["-- Select --"] + list(questions_bank.keys()))

    if category != "-- Select --":

        if "q_index" not in st.session_state:
            st.session_state.q_index = 0
            st.session_state.questions = random.sample(questions_bank[category], len(questions_bank[category]))
            st.session_state.scores = []
            st.session_state.times = []
            st.session_state.voice_text = ""
            st.session_state.follow_voice_text = ""
            st.session_state.answered_data = []   # ✅ store answers here

        q_list = st.session_state.questions

        if st.session_state.q_index < len(q_list):

            q = q_list[st.session_state.q_index]

            st.subheader(f"Question {st.session_state.q_index + 1}")
            st.write(q)

            if "start_time" not in st.session_state:
                st.session_state.start_time = time.time()

            # -------- VOICE --------
            if st.button("🎙 Start Speaking"):
                st.session_state.stop_flag, st.session_state.thread, st.session_state.text_data = start_listening()
                st.session_state.listening = True

            if st.session_state.get("listening", False):
                st.markdown('<p class="speaking">🎤 Listening... Click STOP</p>', unsafe_allow_html=True)

            if st.session_state.get("listening", False):
                if st.button("⏹ Stop"):
                    st.session_state.stop_flag["stop"] = True
                    st.session_state.thread.join()
                    st.session_state.voice_text = st.session_state.text_data["text"]
                    st.session_state.listening = False

            answer = st.text_area("Your Answer", value=st.session_state.voice_text)

            # -------- SUBMIT --------
            if st.button("Submit Answer"):

                time_taken = int(time.time() - st.session_state.start_time)
                score, feedback = evaluate(answer)

                st.success(f"Score: {score}/10")
                st.info(feedback)
                st.write(f"⏱ Time: {time_taken} sec")

                st.session_state.scores.append(score)
                st.session_state.times.append(time_taken)

                ideal = model_answers.get(q, "Answer not available")

                st.markdown("### ⭐ Ideal Answer")
                st.success(ideal)

                # ✅ Save question + answer for Answer Evaluation Module
                st.session_state.answered_data.append({
                    "question": q,
                    "user_answer": answer,
                    "score": score,
                    "feedback": feedback,
                    "ideal_answer": ideal,
                    "time_taken": time_taken
                })

                st.session_state.follow_q = random.choice(follow_ups)
                st.session_state.show_follow = True

            # -------- FOLLOW UP --------
            if st.session_state.get("show_follow", False):

                st.warning("Follow-up Question:")
                st.write(st.session_state.follow_q)

                if st.button("🎙 Speak Follow-up"):
                    st.session_state.f_stop, st.session_state.f_thread, st.session_state.f_text = start_listening()
                    st.session_state.follow_listening = True

                if st.session_state.get("follow_listening", False):
                    st.markdown('<p class="speaking">🎤 Listening Follow-up...</p>', unsafe_allow_html=True)

                if st.session_state.get("follow_listening", False):
                    if st.button("⏹ Stop Follow-up"):
                        st.session_state.f_stop["stop"] = True
                        st.session_state.f_thread.join()
                        st.session_state.follow_voice_text = st.session_state.f_text["text"]
                        st.session_state.follow_listening = False

                follow_ans = st.text_area("Your Follow-up Answer", value=st.session_state.follow_voice_text)

                if st.button("Submit Follow-up"):
                    f_score, f_feedback = evaluate(follow_ans)
                    st.success(f"Follow-up Score: {f_score}/10")
                    st.info(f_feedback)
                    
                    # ✅ Store follow-up in the same answered_data entry
                    st.session_state.answered_data[-1]["follow_up_answer"] = follow_ans
                    st.session_state.answered_data[-1]["follow_up_score"] = f_score
                    st.session_state.answered_data[-1]["follow_up_feedback"] = f_feedback
                    st.session_state.follow_done = True

            # -------- NEXT --------
            if st.session_state.get("follow_done", False):
                if st.button("Next Question"):
                    st.session_state.q_index += 1
                    st.session_state.voice_text = ""
                    st.session_state.follow_voice_text = ""
                    st.session_state.start_time = time.time()
                    st.session_state.show_follow = False
                    st.session_state.follow_done = False
                    st.rerun()

        else:
            st.success("🎉 Interview Completed!")

            avg_score = sum(st.session_state.scores) / len(st.session_state.scores)
            avg_time = sum(st.session_state.times) / len(st.session_state.times)

           
           
            st.subheader("📊 Performance Analytics")
            st.write(f"Average Score: {avg_score:.2f}")
            st.write(f"Average Time: {avg_time:.2f} sec")

            fig, ax = plt.subplots()
            ax.plot(st.session_state.scores, marker='o')
            ax.set_title("Score Trend")
            ax.set_xlabel("Questions")
            ax.set_ylabel("Score")

            st.pyplot(fig)

            if st.button("Restart"):
                st.session_state.clear()
                st.rerun()

    # -------- RETURN BUTTON --------
    st.markdown("---")
    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        if st.button("🏠 Return to Dashboard"):
            st.session_state.page = "dashboard"
            st.rerun()