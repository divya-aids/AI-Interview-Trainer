# practice_mode.py

import streamlit as st
import random

# ---------------- PRACTICE QUESTIONS ----------------
practice_questions = {
    "Java": [
        {
            "q": """Pseudo Code:
sum = 0
for i from 1 to 5:
    sum = sum + i
end for

What is the value of sum?""",
            "opts": ["10", "15", "20", "5"],
            "ans": "15",
            "exp": "1 + 2 + 3 + 4 + 5 = 15"
        },
        {
            "q": """Pseudo Code:
x = 10
y = 20
if (x < y)
    result = x + y
else
    result = x - y
end if

What is the value of result?""",
            "opts": ["10", "20", "30", "-10"],
            "ans": "30",
            "exp": "Since x < y, result = 10 + 20 = 30"
        },
        {
            "q": """Pseudo Code:
i = 1
while i <= 3:
    print(i)
    i = i + 1
end while

How many times does the loop execute?""",
            "opts": ["2", "3", "4", "1"],
            "ans": "3",
            "exp": "The loop runs for i = 1, 2, 3"
        },
        {
            "q": """Pseudo Code:
for i from 1 to 3:
    for j from 1 to 2:
        print("*")
    end for
end for

How many times is '*' printed?""",
            "opts": ["3", "5", "6", "2"],
            "ans": "6",
            "exp": "Outer loop = 3 times, Inner loop = 2 times, so 3 × 2 = 6"
        },
        {
            "q": """Pseudo Code:
a = 5
b = 2
result = a % b

What is the value of result?""",
            "opts": ["1", "2", "2.5", "0"],
            "ans": "1",
            "exp": "5 % 2 gives remainder 1"
        },
        {
            "q": """Pseudo Code:
arr = [10, 20, 30, 40]
print(arr[2])

What is the output?""",
            "opts": ["10", "20", "30", "40"],
            "ans": "30",
            "exp": "Array index starts from 0, so arr[2] = 30"
        },
        {
            "q": """Pseudo Code:
class Animal
    method sound()
        print("Animal Sound")
end class

class Dog extends Animal

What OOP concept is used here?""",
            "opts": ["Polymorphism", "Encapsulation", "Inheritance", "Abstraction"],
            "ans": "Inheritance",
            "exp": "Dog extends Animal, so it is inheritance"
        },
        {
            "q": """Pseudo Code:
for i from 1 to 5:
    if i == 3:
        continue
    end if
    print(i)
end for

Which number is skipped?""",
            "opts": ["1", "2", "3", "4"],
            "ans": "3",
            "exp": "continue skips the current iteration when i = 3"
        },
        {
            "q": """Pseudo Code:
for i from 1 to 5:
    if i == 4:
        break
    end if
    print(i)
end for

How many numbers are printed?""",
            "opts": ["2", "3", "4", "5"],
            "ans": "3",
            "exp": "It prints 1, 2, 3 and stops at 4"
        },
        {
            "q": """Pseudo Code:
class Student
    private name
    public setName(n)
        name = n
end class

Which OOP concept is shown?""",
            "opts": ["Inheritance", "Encapsulation", "Abstraction", "Polymorphism"],
            "ans": "Encapsulation",
            "exp": "Private data with public method is encapsulation"
        }
    ],

    "Python": [
        {
            "q": """Pseudo Code:
sum = 0
for i in range(1, 6):
    sum = sum + i

What is the value of sum?""",
            "opts": ["10", "15", "20", "5"],
            "ans": "15",
            "exp": "1 + 2 + 3 + 4 + 5 = 15"
        },
        {
            "q": """Pseudo Code:
x = 7
y = 3
result = x // y

What is the value of result?""",
            "opts": ["2", "2.33", "3", "1"],
            "ans": "2",
            "exp": "// gives floor division result"
        },
        {
            "q": """Pseudo Code:
for i in range(3):
    for j in range(2):
        print(i, j)

How many times does the inner loop execute in total?""",
            "opts": ["3", "5", "6", "2"],
            "ans": "6",
            "exp": "Outer loop = 3, Inner loop = 2, so total = 6"
        },
        {
            "q": """Pseudo Code:
nums = [5, 10, 15, 20]
print(nums[1])

What is the output?""",
            "opts": ["5", "10", "15", "20"],
            "ans": "10",
            "exp": "Index 1 contains 10"
        },
        {
            "q": """Pseudo Code:
x = 10
if x > 5:
    result = "Yes"
else:
    result = "No"

What is the value of result?""",
            "opts": ["Yes", "No", "10", "5"],
            "ans": "Yes",
            "exp": "Since 10 > 5, result is Yes"
        },
        {
            "q": """Pseudo Code:
for i in range(1, 6):
    if i == 4:
        break

How many iterations happen before break?""",
            "opts": ["2", "3", "4", "5"],
            "ans": "3",
            "exp": "Loop runs for 1, 2, 3 and stops at 4"
        },
        {
            "q": """Pseudo Code:
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

Which value is skipped?""",
            "opts": ["1", "2", "3", "4"],
            "ans": "3",
            "exp": "continue skips i = 3"
        },
        {
            "q": """Pseudo Code:
class Car:
    def __init__(self, brand):
        self.brand = brand

Which concept is represented by __init__?""",
            "opts": ["Destructor", "Constructor", "Inheritance", "Loop"],
            "ans": "Constructor",
            "exp": "__init__ is the constructor in Python"
        },
        {
            "q": """Pseudo Code:
class Bird:
    def sound(self):
        print("Bird sound")

class Sparrow(Bird):
    pass

Which OOP concept is used?""",
            "opts": ["Inheritance", "Encapsulation", "Abstraction", "Operator"],
            "ans": "Inheritance",
            "exp": "Sparrow inherits from Bird"
        },
        {
            "q": """Pseudo Code:
a = 4
b = 5
c = a ** b

What is the value of c?""",
            "opts": ["20", "1024", "625", "9"],
            "ans": "1024",
            "exp": "4 ** 5 = 1024"
        }
    ],

    "SQL": [
        {
            "q": "Which query is used to fetch all records from STUDENT table?",
            "opts": [
                "SELECT * FROM STUDENT;",
                "GET * FROM STUDENT;",
                "SHOW STUDENT;",
                "FETCH STUDENT;"
            ],
            "ans": "SELECT * FROM STUDENT;",
            "exp": "SELECT is used to retrieve data"
        },
        {
            "q": "Which query finds students with marks greater than 80?",
            "opts": [
                "SELECT * FROM STUDENT WHERE marks > 80;",
                "SELECT * FROM STUDENT HAVING marks > 80;",
                "SELECT marks > 80 FROM STUDENT;",
                "GET * FROM STUDENT WHERE marks > 80;"
            ],
            "ans": "SELECT * FROM STUDENT WHERE marks > 80;",
            "exp": "WHERE is used to filter rows"
        },
        {
            "q": "Which query sorts employees by salary in descending order?",
            "opts": [
                "SELECT * FROM EMPLOYEE ORDER BY salary DESC;",
                "SELECT * FROM EMPLOYEE SORT salary DESC;",
                "SELECT * FROM EMPLOYEE GROUP BY salary DESC;",
                "SELECT salary DESC FROM EMPLOYEE;"
            ],
            "ans": "SELECT * FROM EMPLOYEE ORDER BY salary DESC;",
            "exp": "ORDER BY is used for sorting"
        },
        {
            "q": "Which query counts total students?",
            "opts": [
                "SELECT COUNT(*) FROM STUDENT;",
                "SELECT TOTAL(*) FROM STUDENT;",
                "SELECT NUMBER(*) FROM STUDENT;",
                "SELECT SUM(*) FROM STUDENT;"
            ],
            "ans": "SELECT COUNT(*) FROM STUDENT;",
            "exp": "COUNT(*) returns total number of rows"
        },
        {
            "q": "Which query shows departments having more than 5 employees?",
            "opts": [
                "SELECT dept_id, COUNT(*) FROM EMPLOYEE GROUP BY dept_id HAVING COUNT(*) > 5;",
                "SELECT dept_id, COUNT(*) FROM EMPLOYEE WHERE COUNT(*) > 5;",
                "SELECT dept_id FROM EMPLOYEE HAVING COUNT(*) > 5;",
                "SELECT dept_id, COUNT(*) FROM EMPLOYEE ORDER BY COUNT(*) > 5;"
            ],
            "ans": "SELECT dept_id, COUNT(*) FROM EMPLOYEE GROUP BY dept_id HAVING COUNT(*) > 5;",
            "exp": "HAVING is used with GROUP BY"
        },
        {
            "q": "Which query finds the second highest salary?",
            "opts": [
                "SELECT MAX(salary) FROM EMPLOYEE WHERE salary < (SELECT MAX(salary) FROM EMPLOYEE);",
                "SELECT SECOND(salary) FROM EMPLOYEE;",
                "SELECT salary FROM EMPLOYEE ORDER BY salary;",
                "SELECT MAX(salary) FROM EMPLOYEE;"
            ],
            "ans": "SELECT MAX(salary) FROM EMPLOYEE WHERE salary < (SELECT MAX(salary) FROM EMPLOYEE);",
            "exp": "This is a subquery for second highest salary"
        },
        {
            "q": "Which SQL function returns the current date?",
            "opts": [
                "CURDATE()",
                "NOWDATE()",
                "TODAY()",
                "DATE()"
            ],
            "ans": "CURDATE()",
            "exp": "CURDATE() returns current date in MySQL"
        },
        {
            "q": "Which constraint ensures unique and not null values?",
            "opts": [
                "FOREIGN KEY",
                "CHECK",
                "PRIMARY KEY",
                "DEFAULT"
            ],
            "ans": "PRIMARY KEY",
            "exp": "PRIMARY KEY uniquely identifies each row and cannot be NULL"
        },
        {
            "q": "Which query joins STUDENT and COURSE tables based on course_id?",
            "opts": [
                "SELECT * FROM STUDENT INNER JOIN COURSE ON STUDENT.course_id = COURSE.course_id;",
                "SELECT * FROM STUDENT JOIN COURSE WHERE STUDENT.course_id = COURSE.course_id;",
                "SELECT * FROM STUDENT, COURSE;",
                "SELECT * FROM STUDENT LEFT course_id COURSE;"
            ],
            "ans": "SELECT * FROM STUDENT INNER JOIN COURSE ON STUDENT.course_id = COURSE.course_id;",
            "exp": "INNER JOIN combines matching rows"
        },
        {
            "q": "Which datatype is used to store decimal values?",
            "opts": [
                "INT",
                "VARCHAR",
                "FLOAT",
                "CHAR"
            ],
            "ans": "FLOAT",
            "exp": "FLOAT stores decimal numbers"
        }
    ]
}

# ---------------- PRACTICE MODE FUNCTION ----------------
def show_practice_mode():
    st.title("📝 Practice Mode")
    st.markdown("Practice with **Pseudo Code & Query-based MCQs** 🚀")
    st.markdown("---")

    # Session states
    if "practice_started" not in st.session_state:
        st.session_state.practice_started = False

    if "practice_submitted" not in st.session_state:
        st.session_state.practice_submitted = False

    if "practice_selected_topic" not in st.session_state:
        st.session_state.practice_selected_topic = None

    if "practice_questions_set" not in st.session_state:
        st.session_state.practice_questions_set = []

    if "practice_score" not in st.session_state:
        st.session_state.practice_score = 0

    if "practice_results" not in st.session_state:
        st.session_state.practice_results = []

    # Select Topic
    topic = st.selectbox(
        "📚 Choose a topic",
        ["-- Select --"] + list(practice_questions.keys())
    )

    num_questions = st.selectbox("🔢 Number of Questions", [3, 5, 10])

    # Start Practice
    if st.button("▶ Start Practice"):
        if topic == "-- Select --":
            st.warning("Please select a topic first!")
        else:
            st.session_state.practice_started = True
            st.session_state.practice_submitted = False
            st.session_state.practice_selected_topic = topic
            st.session_state.practice_questions_set = random.sample(
                practice_questions[topic],
                min(num_questions, len(practice_questions[topic]))
            )

            # Clear old answers
            for i in range(20):
                key = f"practice_q_{i}"
                if key in st.session_state:
                    del st.session_state[key]

            st.rerun()

    # Show Questions
    if st.session_state.practice_started and not st.session_state.practice_submitted:
        st.subheader(f"📖 Topic: {st.session_state.practice_selected_topic}")
        st.markdown("---")

        for i, q_data in enumerate(st.session_state.practice_questions_set):
            st.markdown(f"### Q{i+1}")
            st.code(q_data["q"], language="text")

            st.radio(
                f"Choose your answer for Q{i+1}",
                q_data["opts"],
                key=f"practice_q_{i}"
            )

            st.markdown("---")

        if st.button("✅ Submit Practice Test"):
            st.session_state.practice_submitted = True

            score = 0
            results = []

            for i, q_data in enumerate(st.session_state.practice_questions_set):
                selected_ans = st.session_state.get(f"practice_q_{i}")
                correct_ans = q_data["ans"]

                if selected_ans == correct_ans:
                    score += 1

                results.append({
                    "question": q_data["q"],
                    "selected": selected_ans,
                    "correct": correct_ans,
                    "explanation": q_data["exp"]
                })

            st.session_state.practice_score = score
            st.session_state.practice_results = results
            st.rerun()

    # Show Results
    if st.session_state.practice_submitted:
        score = st.session_state.practice_score
        total = len(st.session_state.practice_questions_set)

        st.markdown("---")
        st.success(f"🎉 Your Score: **{score}/{total}**")

        percentage = (score / total) * 100

        if percentage == 100:
            st.balloons()
            st.info("🔥 Excellent! You got all answers correct.")
        elif percentage >= 60:
            st.info("👏 Good job! Keep practicing to improve more.")
        else:
            st.warning("📌 Keep learning and try again. Practice makes perfect!")

        st.markdown("## 📋 Answer Review")

        for i, result in enumerate(st.session_state.practice_results):
            st.markdown(f"### Q{i+1}")
            st.code(result["question"], language="text")
            st.write(f"**Your Answer:** {result['selected']}")
            st.write(f"**Correct Answer:** {result['correct']}")
            st.info(f"**Explanation:** {result['explanation']}")
            st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("🔄 Try Again"):
                st.session_state.practice_started = False
                st.session_state.practice_submitted = False
                st.session_state.practice_selected_topic = None
                st.session_state.practice_questions_set = []
                st.session_state.practice_results = []
                st.session_state.practice_score = 0

                for i in range(20):
                    key = f"practice_q_{i}"
                    if key in st.session_state:
                        del st.session_state[key]

                st.rerun()

        with col2:
            if st.button("🏠 Return to Dashboard"):
                st.session_state.page = "dashboard"
                st.session_state.practice_started = False
                st.session_state.practice_submitted = False
                st.session_state.practice_selected_topic = None
                st.session_state.practice_questions_set = []
                st.session_state.practice_results = []
                st.session_state.practice_score = 0

                for i in range(20):
                    key = f"practice_q_{i}"
                    if key in st.session_state:
                        del st.session_state[key]

                st.rerun()

    # If not submitted yet, still show dashboard return
    if not st.session_state.practice_submitted:
        st.markdown("---")
        if st.button("🏠 Back to Dashboard"):
            st.session_state.page = "dashboard"
            st.session_state.practice_started = False
            st.session_state.practice_submitted = False
            st.session_state.practice_selected_topic = None
            st.session_state.practice_questions_set = []
            st.session_state.practice_results = []
            st.session_state.practice_score = 0

            for i in range(20):
                key = f"practice_q_{i}"
                if key in st.session_state:
                    del st.session_state[key]

            st.rerun()