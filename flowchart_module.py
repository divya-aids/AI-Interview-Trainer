# flowchart_module.py

import streamlit as st
from graphviz import Source

# ---------------- FLOWCHART DATA ----------------
flowcharts = {

    "Java": {
        "Programming Language": """
        digraph {
            rankdir=TB;
            node [shape=box, style=filled, color=lightblue];

            Start -> "Write Code" -> "Compile" -> "Execute" -> End;
        }
        """,

        "Compiler & Interpreter": """
        digraph {
            rankdir=TB;
            Start -> "Source Code" -> Compiler -> "Bytecode" -> JVM -> "Machine Code" -> End;
        }
        """,

        "Java Buzz Words": """
        digraph {
            Start -> "Platform Independent"
            "Platform Independent" -> "Secure"
            "Secure" -> "Robust"
            "Robust" -> "Multithreaded"
            "Multithreaded" -> End
        }
        """,

        "Datatypes": """
        digraph {
            Start -> "Primitive Types" -> "int, float, char"
            "Primitive Types" -> "Non-Primitive Types"
            "Non-Primitive Types" -> "Array, Object"
            "Array, Object" -> End
        }
        """,

        "Variables": """
        digraph {
            Start -> "Declare Variable" -> "Assign Value" -> "Use Variable" -> End;
        }
        """,

        "Operators": """
        digraph {
            Start -> "Input Values" -> "Apply Operator" -> "Get Result" -> End;
        }
        """,

        "Typecasting": """
        digraph {
            Start -> "Original Type" -> "Convert Type" -> "New Type" -> End;
        }
        """,

        "Methods": """
        digraph {
            Start -> "Define Method" -> "Call Method" -> "Execute Code" -> "Return Value" -> End;
        }
        """,

        "Arrays": """
        digraph {
            Start -> "Declare Array" -> "Initialize" -> "Access via Index" -> End;
        }
        """,

        "OOP Concepts": """
        digraph {
            Start -> Class -> Object -> Encapsulation -> Inheritance -> Polymorphism -> End;
        }
        """,

        "If Statement": """
digraph {
    rankdir=TB;
    Start -> "Condition?"
    "Condition?" -> "Execute If Block" [label="True"]
    "Condition?" -> End [label="False"]
}
""",

"If-Else Statement": """
digraph {
    rankdir=TB;
    Start -> "Condition?"
    "Condition?" -> "If Block" [label="True"]
    "Condition?" -> "Else Block" [label="False"]
    "If Block" -> End
    "Else Block" -> End
}
""",

"Nested If": """
digraph {
    rankdir=TB;
    Start -> "Condition1?"
    "Condition1?" -> "Condition2?" [label="True"]
    "Condition1?" -> End [label="False"]
    "Condition2?" -> "Inner If Block" [label="True"]
    "Condition2?" -> End [label="False"]
}
""",

"For Loop": """
digraph {
    rankdir=TB;
    Start -> "Initialize"
    "Initialize" -> "Condition?"
    "Condition?" -> "Loop Body" [label="True"]
    "Loop Body" -> "Update"
    "Update" -> "Condition?"
    "Condition?" -> End [label="False"]
}
""",

"While Loop": """
digraph {
    rankdir=TB;
    Start -> "Condition?"
    "Condition?" -> "Loop Body" [label="True"]
    "Loop Body" -> "Condition?"
    "Condition?" -> End [label="False"]
}
""",

"Do While Loop": """
digraph {
    rankdir=TB;
    Start -> "Loop Body"
    "Loop Body" -> "Condition?"
    "Condition?" -> "Loop Body" [label="True"]
    "Condition?" -> End [label="False"]
}
""",

"Break Statement": """
digraph {
    rankdir=TB;
    Start -> "Loop Start"
    "Loop Start" -> "Condition?"
    "Condition?" -> "Break?" 
    "Break?" -> End [label="Yes"]
    "Break?" -> "Continue Loop" [label="No"]
    "Continue Loop" -> "Loop Start"
}
""",

"Continue Statement": """
digraph {
    rankdir=TB;
    Start -> "Loop Start"
    "Loop Start" -> "Condition?"
    "Condition?" -> "Continue?"
    "Continue?" -> "Next Iteration" [label="Yes"]
    "Continue?" -> "Execute Remaining Code" [label="No"]
    "Execute Remaining Code" -> "Next Iteration"
    "Next Iteration" -> "Loop Start"
}
"""

    },

    "Python": {
        "Introduction to Python": """
        digraph {
            Start -> "Write Code" -> "Interpreter Executes" -> Output -> End;
        }
        """,

        "Data Types": """
        digraph {
            Start -> "Variable" -> "Assign Value" -> "Type Decided Automatically" -> End;
        }
        """,

        "Operators": """
        digraph {
            Start -> "Operands" -> "Apply Operator" -> "Result" -> End;
        }
        """,

        "Control Structures": """
        digraph {
            Start -> Condition
            Condition -> "True Block" [label="Yes"]
            Condition -> "False Block" [label="No"]
            "True Block" -> End
            "False Block" -> End
        }
        """,

        "Functions": """
        digraph {
            Start -> "Define Function" -> "Call Function" -> "Execute" -> "Return Value" -> End;
        }
        """,

        "OOP": """
        digraph {
            Class -> Object -> Methods -> Attributes -> End;
        }
        """,

        "Modules": """
        digraph {
            Start -> "Import Module" -> "Use Functions" -> End;
        }
        """,

         "If Statement": """
digraph {
    rankdir=TB;
    Start -> "if condition"
    "if condition" -> "Execute if block" [label="True"]
    "if condition" -> End [label="False"]
}
""",

"If-Else Statement": """
digraph {
    rankdir=TB;
    Start -> "if condition"
    "if condition" -> "if block" [label="True"]
    "if condition" -> "else block" [label="False"]
    "if block" -> End
    "else block" -> End
}
""",

"Elif Statement": """
digraph {
    rankdir=TB;
    Start -> "if condition"
    "if condition" -> "if block" [label="True"]
    "if condition" -> "elif condition" [label="False"]
    "elif condition" -> "elif block" [label="True"]
    "elif condition" -> "else block" [label="False"]
    "elif block" -> End
    "else block" -> End
}
""",

"Nested If": """
digraph {
    rankdir=TB;
    Start -> "if condition1"
    "if condition1" -> "if condition2" [label="True"]
    "if condition1" -> End [label="False"]
    "if condition2" -> "inner block" [label="True"]
    "if condition2" -> End [label="False"]
}
""",

"For Loop": """
digraph {
    rankdir=TB;
    Start -> "Iterable"
    "Iterable" -> "Next Item?"
    "Next Item?" -> "Loop Body" [label="Yes"]
    "Loop Body" -> "Next Item?"
    "Next Item?" -> End [label="No"]
}
""",

"While Loop": """
digraph {
    rankdir=TB;
    Start -> "Condition?"
    "Condition?" -> "Loop Body" [label="True"]
    "Loop Body" -> "Condition?"
    "Condition?" -> End [label="False"]
}
""",

# Python does NOT have do-while
"Do While (Simulated)": """
digraph {
    rankdir=TB;
    Start -> "Loop Body"
    "Loop Body" -> "Condition?"
    "Condition?" -> "Loop Body" [label="True"]
    "Condition?" -> End [label="False"]
}
""",

"Break Statement": """
digraph {
    rankdir=TB;
    Start -> "Loop Start"
    "Loop Start" -> "Condition?"
    "Condition?" -> "Break?"
    "Break?" -> End [label="Yes"]
    "Break?" -> "Continue Loop" [label="No"]
    "Continue Loop" -> "Loop Start"
}
""",

"Continue Statement": """
digraph {
    rankdir=TB;
    Start -> "Loop Start"
    "Loop Start" -> "Condition?"
    "Condition?" -> "Continue?"
    "Continue?" -> "Next Iteration" [label="Yes"]
    "Continue?" -> "Execute Remaining Code" [label="No"]
    "Execute Remaining Code" -> "Next Iteration"
    "Next Iteration" -> "Loop Start"
}
"""

    },

    "SQL": {
        "What is SQL": """
        digraph {
            Start -> "Write Query" -> "Execute Query" -> "Fetch Data" -> End;
        }
        """,

        "Primary Key": """
        digraph {
            Start -> "Table Row" -> "Assign Unique ID" -> "Primary Key" -> End;
        }
        """,

        "Foreign Key": """
        digraph {
            Start -> "Child Table" -> "Reference Parent Table" -> "Maintain Relation" -> End;
        }
        """,

        "Joins": """
        digraph {
            Table1 -> Join
            Table2 -> Join
            Join -> Result -> End;
        }
        """,

        "Normalization": """
        digraph {
            Start -> "Remove Redundancy" -> "Split Tables" -> "Improve Structure" -> End;
        }
        """,

        "Indexes": """
        digraph {
            Start -> "Create Index" -> "Fast Search" -> End;
        }
        """,

        "Views": """
        digraph {
            Start -> "Create View" -> "Virtual Table" -> End;
        }
        """,

        "Stored Procedure": """
        digraph {
            Start -> "Write Procedure" -> "Store in DB" -> "Execute" -> End;
        }
        """
    }
}

# ---------------- MAIN FUNCTION ----------------
def show_flowchart_module():
    st.title("🔄 Flowchart Visualization")

    st.markdown("### 📊 Learn Concepts Visually")

    category = st.selectbox(
        "Select Category",
        ["-- Select --"] + list(flowcharts.keys())
    )

    if category != "-- Select --":

        concept = st.selectbox(
            "Select Concept",
            ["-- Select --"] + list(flowcharts[category].keys())
        )

        if concept != "-- Select --":

            st.markdown("---")

            st.subheader(f"🔷 {concept} Flowchart")

            # ✅ CENTER ALIGNMENT
            col1, col2, col3 = st.columns([1, 1, 1])

            with col2:
               

                st.markdown(
                    """
                    <div style="height:50px; overflow:auto;">
                    """,
                    unsafe_allow_html=True
                )
                
                st.graphviz_chart(flowcharts[category][concept], use_container_width=True)

    st.markdown("---")

    if st.button("🏠 Return to Dashboard"):
        st.session_state.page = "dashboard"