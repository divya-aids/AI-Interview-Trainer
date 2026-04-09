# concept_learning.py

import streamlit as st

# ---------------- TOPICS ----------------
topics = {
    "Java": [
        "Programming Language","Compiler & Interpreter","Java Buzz Words",
        "Datatypes","Variables","Operators","Typecasting","Methods","Arrays","OOP Concepts"
    ],
    "SQL": [
        "What is SQL","Primary Key","Foreign Key","Joins",
        "Normalization","Indexes","Views","Stored Procedure"
    ],
    "Python": [
        "Introduction to Python","Data Types","Operators",
        "Control Structures","Functions","OOP","Modules"
    ]
}

# ---------------- EXPLANATIONS ----------------
explanations = {
    "Programming Language": {
        "def": "A programming language is a structured way to communicate instructions to a computer so it can perform tasks.",
        "points": [
            "Provides syntax and rules for writing programs",
            "Used to build applications, websites, and systems",
            "Examples include Java, Python, C++"
        ],
        "example": "Writing a Java program to print 'Hello World'.",
        "why": "It is the foundation of all software development."
    },
    "Compiler & Interpreter": {
        "def": "Tools used to convert human-readable code into machine code.",
        "points": [
            "Compiler translates the entire program at once",
            "Interpreter executes code line-by-line",
            "Java uses both (compiler + JVM)"
        ],
        "example": "javac compiles Java code, JVM runs it.",
        "why": "They enable code execution on machines."
    },
    "Java Buzz Words": {
        "def": "Buzzwords describe the main features and selling points of Java.",
        "points": [
            "Platform Independent — runs on any OS via JVM",
            "Object-Oriented — everything modeled as objects",
            "Secure and Robust — strong memory management",
            "Multithreaded — supports concurrent execution"
        ],
        "example": "Java runs on any OS due to the JVM abstraction layer.",
        "why": "Helps understand why Java became widely adopted."
    },
    "Datatypes": {
        "def": "Datatypes define the type of data a variable can store.",
        "points": [
            "Primitive: int, float, char, boolean",
            "Non-primitive: arrays, objects, strings",
            "Each datatype uses a specific amount of memory"
        ],
        "example": "int age = 20;",
        "why": "Ensures correct memory usage and valid operations."
    },
    "Variables": {
        "def": "Variables are named containers used to store data values.",
        "points": [
            "Must be declared with a datatype before use",
            "Value can change during execution",
            "Scope determines where a variable is accessible"
        ],
        "example": "int x = 10;",
        "why": "Allows programs to store and manipulate data dynamically."
    },
    "Operators": {
        "def": "Operators are symbols that perform operations on operands.",
        "points": [
            "Arithmetic: +, -, *, /, %",
            "Relational: >, <, ==, !=",
            "Logical: &&, ||, !"
        ],
        "example": "int result = a + b;",
        "why": "Core building blocks for calculations and decision-making."
    },
    "Typecasting": {
        "def": "Typecasting converts a variable from one datatype to another.",
        "points": [
            "Implicit (widening) — automatic, safe conversion",
            "Explicit (narrowing) — manual, may lose precision",
            "Used when different datatypes interact"
        ],
        "example": "int x = (int) 3.5;  // result: 3",
        "why": "Prevents type mismatch errors in expressions."
    },
    "Methods": {
        "def": "Methods are named, reusable blocks of code that perform a specific task.",
        "points": [
            "Improve modularity and readability",
            "Can accept parameters and return values",
            "static methods belong to the class, not an instance"
        ],
        "example": "int add(int a, int b) { return a + b; }",
        "why": "Reduces code repetition and enables reuse."
    },
    "Arrays": {
        "def": "Arrays store multiple values of the same type in a contiguous memory block.",
        "points": [
            "Fixed size — declared at creation",
            "Zero-indexed — first element at index 0",
            "Efficient random access via index"
        ],
        "example": "int[] arr = {1, 2, 3};  arr[0] == 1",
        "why": "Handles collections of homogeneous data efficiently."
    },
    "OOP Concepts": {
        "def": "Object-Oriented Programming organises code using objects and classes.",
        "points": [
            "Encapsulation — hide internal state",
            "Inheritance — reuse parent class features",
            "Polymorphism — same interface, different behaviour",
            "Abstraction — show only what's necessary"
        ],
        "example": "class Student { String name; void study() {} }",
        "why": "Enables scalable, maintainable, and reusable software design."
    },
    "What is SQL": {
        "def": "SQL (Structured Query Language) is used to interact with relational databases.",
        "points": [
            "Supports CRUD: Create, Read, Update, Delete",
            "Works with relational databases like MySQL, PostgreSQL",
            "Declarative — you describe WHAT you want, not HOW"
        ],
        "example": "SELECT * FROM students WHERE grade = 'A';",
        "why": "Essential skill for data management and backend development."
    },
    "Primary Key": {
        "def": "A primary key is a column that uniquely identifies each row in a table.",
        "points": [
            "Must be unique — no two rows share the same value",
            "Cannot be NULL",
            "Each table can have only one primary key"
        ],
        "example": "student_id INT PRIMARY KEY",
        "why": "Guarantees row uniqueness and enables fast lookups."
    },
    "Foreign Key": {
        "def": "A foreign key is a column that references the primary key of another table.",
        "points": [
            "Creates a relationship between two tables",
            "Enforces referential integrity",
            "A row cannot reference a non-existent parent row"
        ],
        "example": "student_id in marks table → references students.student_id",
        "why": "Foundation of relational database design."
    },
    "Joins": {
        "def": "Joins combine rows from two or more tables based on a related column.",
        "points": [
            "INNER JOIN — only matching rows from both tables",
            "LEFT JOIN — all rows from left + matching right",
            "RIGHT JOIN — all rows from right + matching left"
        ],
        "example": "SELECT * FROM students INNER JOIN marks ON students.id = marks.student_id",
        "why": "Essential for querying data spread across multiple tables."
    },
    "Normalization": {
        "def": "Normalization organises a database to reduce redundancy and improve integrity.",
        "points": [
            "1NF — atomic columns, no repeating groups",
            "2NF — remove partial dependencies",
            "3NF — remove transitive dependencies"
        ],
        "example": "Splitting student address into a separate table.",
        "why": "Leads to efficient, consistent, and maintainable database design."
    },
    "Indexes": {
        "def": "An index is a data structure that speeds up data retrieval on a table column.",
        "points": [
            "Acts like a book's index — O(log n) lookup",
            "Speeds up SELECT queries dramatically",
            "Consumes extra disk space; slows INSERT/UPDATE slightly"
        ],
        "example": "CREATE INDEX idx_id ON students(student_id);",
        "why": "Critical for performance on large datasets."
    },
    "Views": {
        "def": "A view is a virtual table defined by a saved SQL SELECT query.",
        "points": [
            "Does not store data itself — computed on query",
            "Simplifies complex queries into a reusable name",
            "Can restrict access to sensitive columns"
        ],
        "example": "CREATE VIEW top_students AS SELECT * FROM students WHERE gpa > 3.5;",
        "why": "Improves security and simplifies query logic."
    },
    "Stored Procedure": {
        "def": "A stored procedure is a precompiled set of SQL statements stored in the database.",
        "points": [
            "Executes on the database server — reduces network traffic",
            "Can accept parameters and return results",
            "Improves performance through precompilation"
        ],
        "example": "CALL get_student_by_id(101);",
        "why": "Enables reusable, efficient server-side database logic."
    },
    "Introduction to Python": {
        "def": "Python is a high-level, interpreted, general-purpose programming language.",
        "points": [
            "Clean, readable syntax — close to English",
            "Used in AI, web development, data science, automation",
            "Dynamically typed — no need to declare variable types"
        ],
        "example": "print('Hello, World!')",
        "why": "One of the most popular languages for beginners and professionals alike."
    },
    "Data Types": {
        "def": "Data types define the kind of value a variable holds in Python.",
        "points": [
            "int, float, str, bool — basic types",
            "list, tuple, dict, set — collection types",
            "Dynamic typing — type determined at runtime"
        ],
        "example": "x = 10  |  name = 'Sam'  |  pi = 3.14",
        "why": "Understanding types prevents bugs and enables correct data manipulation."
    },
    "Operators": {
        "def": "Operators perform operations on values and variables.",
        "points": [
            "Arithmetic: +, -, *, /, //, %, **",
            "Comparison: ==, !=, >, <, >=, <=",
            "Logical: and, or, not"
        ],
        "example": "result = 10 ** 2  # 100  |  5 // 2  # 2",
        "why": "Essential for writing any computational logic."
    },
    "Control Structures": {
        "def": "Control structures determine the flow of execution in a program.",
        "points": [
            "if / elif / else for conditional branching",
            "for and while loops for iteration",
            "break, continue, pass for loop control"
        ],
        "example": "if score >= 90: print('A')  elif score >= 80: print('B')",
        "why": "The backbone of all program logic and decision-making."
    },
    "Functions": {
        "def": "Functions are named, reusable blocks of code defined with the def keyword.",
        "points": [
            "Can accept parameters and return values",
            "Promotes DRY (Don't Repeat Yourself) principle",
            "Lambda functions allow anonymous one-liners"
        ],
        "example": "def add(a, b): return a + b  |  add(3, 4) → 7",
        "why": "Makes code modular, readable, and testable."
    },
    "OOP": {
        "def": "Python supports object-oriented programming through classes and objects.",
        "points": [
            "class keyword defines a blueprint",
            "__init__ is the constructor method",
            "Supports inheritance, polymorphism, and encapsulation"
        ],
        "example": "class Dog: def __init__(self, name): self.name = name",
        "why": "Enables complex programs to be organized and scaled effectively."
    },
    "Modules": {
        "def": "Modules are Python files containing reusable code — functions, classes, variables.",
        "points": [
            "Use import to include a module",
            "Standard library: math, os, sys, random, datetime",
            "Third-party modules installed via pip"
        ],
        "example": "import math  |  math.sqrt(16)  # 4.0",
        "why": "Prevents code duplication and enables code sharing across projects."
    }
}

# ---------------- MCQ BANK ----------------
mcq_bank = {
    "Programming Language": [
        {"q":"What is a programming language?",
         "opts":["Way to communicate with computer","Hardware device","Network protocol","Storage medium"],
         "ans":0,
         "exp":"Programming languages provide syntax to write instructions for computers."},
        {"q":"Which of the following is a high-level language?",
         "opts":["Assembly","Java","Binary","Machine code"],
         "ans":1,
         "exp":"Java is a high-level language; assembly and binary are low-level."},
        {"q":"What does 'platform independent' mean?",
         "opts":["Runs on any OS","Requires Windows","Needs GPU","None of these"],
         "ans":0,
         "exp":"Platform independence means the code runs on any operating system."}
    ],
    "Compiler & Interpreter": [
        {"q":"What does a compiler do?",
         "opts":["Translates entire program at once","Executes line by line","Designs UI","Manages memory"],
         "ans":0,
         "exp":"A compiler converts the full source code to machine code in one step."},
        {"q":"Which executes code line by line?",
         "opts":["Compiler","Linker","Interpreter","Assembler"],
         "ans":2,
         "exp":"An interpreter processes and executes code one line at a time."},
        {"q":"Java uses which combination?",
         "opts":["Compiler only","Interpreter only","Compiler + JVM","Assembler only"],
         "ans":2,
         "exp":"Java code is compiled to bytecode, then interpreted by the JVM."}
    ],
    "Java Buzz Words": [
        {"q":"Which is a Java buzzword?",
         "opts":["Platform Independent","Unsafe","Manual Memory","None"],
         "ans":0,
         "exp":"Platform independence is a core Java feature enabled by the JVM."},
        {"q":"Java supports which programming paradigm?",
         "opts":["Only procedural","Object-Oriented","Only functional","Assembly"],
         "ans":1,
         "exp":"Java is primarily an object-oriented programming language."},
        {"q":"What enables Java's platform independence?",
         "opts":["Operating system","JVM","CPU","RAM"],
         "ans":1,
         "exp":"The Java Virtual Machine (JVM) abstracts the underlying hardware and OS."}
    ],
    "Datatypes": [
        {"q":"Which is a primitive datatype in Java?",
         "opts":["String","Array","int","Object"],
         "ans":2,
         "exp":"int is a primitive datatype; String, Array, and Object are non-primitive."},
        {"q":"Which datatype stores true/false?",
         "opts":["int","char","boolean","float"],
         "ans":2,
         "exp":"The boolean datatype stores only true or false values."},
        {"q":"How many bytes does a Java int use?",
         "opts":["1","2","4","8"],
         "ans":2,
         "exp":"A Java int is a 32-bit signed integer, occupying 4 bytes."}
    ],
    "Variables": [
        {"q":"What is a variable?",
         "opts":["Named memory location","Fixed constant","Database table","Network node"],
         "ans":0,
         "exp":"A variable is a named container in memory that stores data."},
        {"q":"Which keyword declares a constant in Java?",
         "opts":["var","const","final","static"],
         "ans":2,
         "exp":"The 'final' keyword in Java declares a constant — its value cannot change."},
        {"q":"Which is a valid Java variable name?",
         "opts":["2count","_myVar","my-var","class"],
         "ans":1,
         "exp":"Variable names can start with _ or a letter, not a digit or hyphen."}
    ],
    "Operators": [
        {"q":"What does the % operator do?",
         "opts":["Division","Modulus (remainder)","Multiplication","Exponentiation"],
         "ans":1,
         "exp":"% returns the remainder of integer division. 10 % 3 = 1."},
        {"q":"Which operator checks equality?",
         "opts":["=","==","===","!="],
         "ans":1,
         "exp":"== checks equality of values; = is the assignment operator."},
        {"q":"What is the result of 5 > 3 && 2 < 1?",
         "opts":["true","false","error","null"],
         "ans":1,
         "exp":"&& requires both conditions true. 2 < 1 is false, so the whole expression is false."}
    ],
    "Typecasting": [
        {"q":"What is typecasting?",
         "opts":["Converting one datatype to another","Declaring variables","Creating loops","None"],
         "ans":0,
         "exp":"Typecasting converts a value from one data type to another."},
        {"q":"int x = (int) 3.9; What is x?",
         "opts":["4","3","3.9","Error"],
         "ans":1,
         "exp":"Explicit casting from double to int truncates the decimal — result is 3."},
        {"q":"Which is implicit (widening) conversion?",
         "opts":["int to double","double to int","long to int","float to byte"],
         "ans":0,
         "exp":"Widening conversion (int → double) is automatic since no data is lost."}
    ],
    "Methods": [
        {"q":"What is a method?",
         "opts":["Variable","Reusable block of code","Database","Loop"],
         "ans":1,
         "exp":"A method is a named, reusable block of code that performs a specific task."},
        {"q":"What keyword is needed for a method that returns nothing?",
         "opts":["null","none","void","empty"],
         "ans":2,
         "exp":"'void' indicates the method returns no value."},
        {"q":"What is method overloading?",
         "opts":["Same name, different parameters","Different names","Inheritance only","None"],
         "ans":0,
         "exp":"Overloading means multiple methods share a name but differ in parameters."}
    ],
    "Arrays": [
        {"q":"What index does a Java array start at?",
         "opts":["1","0","-1","Depends"],
         "ans":1,
         "exp":"Arrays in Java (and most languages) are zero-indexed; first element is at index 0."},
        {"q":"What is the size of int[] arr = new int[5]?",
         "opts":["4","5","6","0"],
         "ans":1,
         "exp":"new int[5] creates an array with 5 elements, indices 0–4."},
        {"q":"Can an array store mixed datatypes in Java?",
         "opts":["Yes","No","Only primitives","Only objects"],
         "ans":1,
         "exp":"Java arrays are typed; they store only one datatype."}
    ],
    "OOP Concepts": [
        {"q":"Which OOP concept hides internal state?",
         "opts":["Inheritance","Encapsulation","Polymorphism","Abstraction"],
         "ans":1,
         "exp":"Encapsulation restricts direct access to an object's data via access modifiers."},
        {"q":"What does inheritance allow?",
         "opts":["New syntax","Reuse of parent class features","Faster I/O","None"],
         "ans":1,
         "exp":"Inheritance lets a child class acquire properties and methods from a parent class."},
        {"q":"Polymorphism means?",
         "opts":["Many forms","One form","No forms","Two forms only"],
         "ans":0,
         "exp":"Polymorphism allows objects to take many forms; same method, different behaviour."}
    ],
    # ---------------- SQL ----------------
    "What is SQL": [
        {"q":"SQL stands for?",
         "opts":["Structured Query Language","Simple Query Logic","System Query Layer","None"],
         "ans":0,
         "exp":"SQL = Structured Query Language, used to manage relational databases."},
        {"q":"Which command retrieves data?",
         "opts":["INSERT","DELETE","SELECT","UPDATE"],
         "ans":2,
         "exp":"SELECT retrieves rows from one or more tables."},
        {"q":"Which SQL command adds a new row?",
         "opts":["ADD","INSERT INTO","NEW ROW","APPEND"],
         "ans":1,
         "exp":"INSERT INTO tablename VALUES (...) adds a new record."}
    ],
    "Primary Key": [
        {"q":"What is a primary key?",
         "opts":["Unique row identifier","Duplicate field","Optional column","Foreign reference"],
         "ans":0,
         "exp":"A primary key uniquely identifies every row in a table."},
        {"q":"Can a primary key be NULL?",
         "opts":["Yes","No","Sometimes","Depends on DB"],
         "ans":1,
         "exp":"Primary keys must be NOT NULL and unique."},
        {"q":"How many primary keys can a table have?",
         "opts":["Unlimited","Two","One","None"],
         "ans":2,
         "exp":"A table can have only one primary key (which may span multiple columns as composite)."}
    ],
    "Foreign Key": [
        {"q":"What does a foreign key reference?",
         "opts":["Any column","Primary key of another table","Index","View"],
         "ans":1,
         "exp":"A foreign key references the primary key of a related table."},
        {"q":"Foreign keys enforce?",
         "opts":["Speed","Referential integrity","Indexes","Joins"],
         "ans":1,
         "exp":"Foreign keys ensure you can't add a record that references a non-existent parent row."},
        {"q":"Can a foreign key be NULL?",
         "opts":["Yes","No","Depends","Never"],
         "ans":0,
         "exp":"Foreign keys can be NULL (meaning no parent relationship is required for that row)."}
    ],
    "Joins": [
    {"q":"What is the purpose of a JOIN in SQL?",
     "opts":["To delete tables","To combine rows from two or more tables","To create a database","To rename columns"],
     "ans":1,
     "exp":"JOIN is used to combine data from multiple tables based on a related column."},
    {"q":"Which JOIN returns only matching rows from both tables?",
     "opts":["LEFT JOIN","RIGHT JOIN","INNER JOIN","FULL JOIN"],
     "ans":2,
     "exp":"INNER JOIN returns only the rows where there is a match in both tables."},
    {"q":"Which JOIN returns all rows from the left table and matching rows from the right table?",
     "opts":["LEFT JOIN","RIGHT JOIN","INNER JOIN","CROSS JOIN"],
     "ans":0,
     "exp":"LEFT JOIN returns all rows from the left table and matched rows from the right table."}
],

"Normalization": [
    {"q":"What is normalization in SQL?",
     "opts":["Increasing redundancy","Organizing data to reduce redundancy","Deleting duplicate rows","Creating indexes"],
     "ans":1,
     "exp":"Normalization organizes tables to reduce redundancy and improve data integrity."},
      {"q":"Which normal form removes repeating groups?",
     "opts":["1NF","2NF","3NF","BCNF"],
     "ans":0,
     "exp":"First Normal Form (1NF) removes repeating groups and ensures atomic values."},
    {"q":"Which normal form removes transitive dependency?",
     "opts":["1NF","2NF","3NF","4NF"],
     "ans":2,
     "exp":"Third Normal Form (3NF) removes transitive dependency."}
],

"Indexes": [
    {"q":"What is the main purpose of an index in SQL?",
     "opts":["To delete rows faster","To speed up data retrieval","To store duplicate data","To reduce table size"],
     "ans":1,
     "exp":"Indexes improve the speed of SELECT queries by allowing faster lookup of rows."},
    {"q":"Which SQL command is used to create an index?",
     "opts":["MAKE INDEX","ADD INDEX","CREATE INDEX","BUILD INDEX"],
     "ans":2,
     "exp":"The correct syntax is CREATE INDEX index_name ON table_name(column_name);" },
    {"q":"What is one disadvantage of indexes?",
     "opts":["They slow down SELECT queries","They consume extra storage","They remove duplicates","They prevent joins"],
     "ans":1,
     "exp":"Indexes consume additional disk space and can slightly slow INSERT/UPDATE operations."}
],

"Views": [
    {"q":"What is a view in SQL?",
     "opts":["A physical table","A virtual table based on a query","A datatype","A stored procedure"],
     "ans":1,
     "exp":"A view is a virtual table created using a SQL SELECT statement."},
    {"q":"Which command is used to create a view?",
     "opts":["CREATE TABLE","CREATE VIEW","MAKE VIEW","ADD VIEW"],
     "ans":1,
     "exp":"The correct command is CREATE VIEW view_name AS SELECT ..."},
    {"q":"Does a view store data permanently like a table?",
     "opts":["Yes","No","Only sometimes","Depends on database"],
     "ans":1,
     "exp":"A normal SQL view does not store data permanently; it displays query results dynamically."}
],

"Stored Procedure": [
    {"q":"What is a stored procedure?",
     "opts":["A database table","A precompiled set of SQL statements","A type of index","A view"],
     "ans":1,
     "exp":"A stored procedure is a saved and executable set of SQL statements stored in the database."},
    {"q":"What is one advantage of stored procedures?",
     "opts":["They increase redundancy","They improve performance","They replace primary keys","They remove tables"],
     "ans":1,
     "exp":"Stored procedures improve performance because they are precompiled and run on the database server."},
    {"q":"Can stored procedures accept parameters?",
     "opts":["Yes","No","Only in MySQL","Only in Oracle"],
     "ans":0,
     "exp":"Yes, stored procedures can accept input parameters and return output."}
],


    # ---------------- Python ----------------
    "Introduction to Python": [
        {"q":"Python is which type of language?",
         "opts":["Compiled only","Interpreted","Assembly","None"],
         "ans":1,
         "exp":"Python is interpreted — code is executed line by line at runtime."},
        {"q":"Which symbol starts a comment in Python?",
         "opts":["//","#","/* */","--"],
         "ans":1,
         "exp":"# is used for single-line comments in Python."},
        {"q":"Python supports which paradigms?",
         "opts":["Only OOP","Only procedural","OOP, functional, procedural","Only functional"],
         "ans":2,
         "exp":"Python is multi-paradigm: it supports procedural, OOP, and functional styles."}
    ],
    "Data Types": [
        {"q":"Which is NOT a Python data type?",
         "opts":["int","char","str","bool"],
         "ans":1,
         "exp":"Python has no 'char' type; single characters are just str of length 1."},
        {"q":"What type is x = [1,2,3] in Python?",
         "opts":["tuple","set","list","dict"],
         "ans":2,
         "exp":"Square brackets create a list, which is ordered and mutable."},
        {"q":"Which type is immutable in Python?",
         "opts":["list","dict","tuple","set"],
         "ans":2,
         "exp":"Tuples are immutable — their contents cannot be changed after creation."}
    ],
    "Operators": [
        {"q":"What does ** do in Python?",
         "opts":["Multiply","Exponentiation","Pointer","Comment"],
         "ans":1,
         "exp":"** is the exponentiation operator. 2**3 = 8."},
        {"q":"What is the result of 7 // 2?",
         "opts":["3.5","3","4","Error"],
         "ans":1,
         "exp":"// is floor division; 7 // 2 = 3 (discards remainder)."},
        {"q":"Which operator checks object identity?",
         "opts":["==","is","===","equals"],
         "ans":1,
         "exp":"'is' checks if two variables point to the same object in memory."}
    ],
    "Control Structures": [
        {"q":"Which loop is used for definite iterations?",
         "opts":["while","do-while","for","goto"],
         "ans":2,
         "exp":"'for' loops iterate over a sequence a known number of times."},
        {"q":"What does 'break' do in a loop?",
         "opts":["Skips iteration","Exits the loop","Restarts loop","None"],
         "ans":1,
         "exp":"'break' immediately exits the enclosing loop."},
        {"q":"What does 'continue' do?",
         "opts":["Exits loop","Skips to next iteration","Breaks program","None"],
         "ans":1,
         "exp":"'continue' skips the rest of the current iteration and moves to the next."}
    ],
    "Functions": [
        {"q":"What keyword defines a function in Python?",
         "opts":["func","function","def","fn"],
         "ans":2,
         "exp":"'def' is the keyword used to define a function in Python."},
        {"q":"What does a function return if no return statement?",
         "opts":["0","False","None","Error"],
         "ans":2,
         "exp":"Python functions implicitly return None when no return statement is present."},
        {"q":"What is a lambda function?",
         "opts":["A class method","A named function","An anonymous one-liner","A module"],
         "ans":2,
         "exp":"Lambda creates small anonymous functions: lambda x: x*2"}
    ],
    "OOP": [
        {"q":"Which method is Python's constructor?",
         "opts":["__new__","__start__","__init__","constructor"],
         "ans":2,
         "exp":"__init__ is called automatically when a new object is created."},
        {"q":"How is inheritance specified in Python?",
         "opts":["class Child extends Parent","class Child: inherits Parent","class Child(Parent):","inherit Child from Parent"],
         "ans":2,
         "exp":"Syntax: class Child(Parent): — pass the parent class in parentheses."},
        {"q":"What is self in Python classes?",
         "opts":["A keyword","Reference to current instance","Global variable","Module name"],
         "ans":1,
         "exp":"'self' refers to the current instance of the class (like 'this' in Java)."}
    ],
    "Modules": [
        {"q":"How do you import a module in Python?",
         "opts":["include math","require math","import math","use math"],
         "ans":2,
         "exp":"import math loads the math module into your script."},
        {"q":"Which module provides mathematical functions?",
         "opts":["sys","os","math","random"],
         "ans":2,
         "exp":"The math module provides sqrt, ceil, floor, pi, etc."},
        {"q":"What does 'from math import sqrt' do?",
         "opts":["Imports everything","Imports only sqrt","Imports math class","Creates sqrt variable"],
         "ans":1,
         "exp":"This imports only the sqrt function from math, so you call sqrt() without math.sqrt()."}
    ]
}

# ----------------- SHOW CONCEPT LEARNING -----------------
def show_concept_learning():
    st.title("📘 Learn Concepts & Practice MCQs")

    # Select topic category
    category = st.selectbox("Choose a category", ["-- Select --"] + list(topics.keys()))
    if category != "-- Select --":
        concept_list = topics[category]
        concept = st.selectbox("Choose a concept", ["-- Select --"] + concept_list)

        if concept != "-- Select --":
            # Show concept explanation
            data = explanations[concept]
            st.subheader(f"💡 {concept}")
            st.write(f"**Definition:** {data['def']}")
            st.write("**Key Points:**")
            for p in data['points']:
                st.markdown(f"- {p}")
            st.write(f"**Example:** {data['example']}")
            st.write(f"**Why:** {data['why']}")

            # Show quiz for this concept
            if concept in mcq_bank:
                questions = mcq_bank[concept]
                st.markdown("---")
                st.subheader("📝 Quiz")
                user_answers = []
                for i, q_data in enumerate(questions):
                    st.markdown(f"**Q{i+1}: {q_data['q']}**")
                    selected = st.radio(f"Select answer for Q{i+1}", q_data["opts"], key=f"{concept}_{i}")
                    user_answers.append(selected)

                if st.button("Submit Quiz", key=f"submit_{concept}"):
                    score = 0
                    for i, q_data in enumerate(questions):
                        correct_answer = q_data["opts"][q_data["ans"]]
                        if user_answers[i] == correct_answer:
                            score += 1
                    st.success(f"Your Score: {score}/{len(questions)}")
                    for i, q_data in enumerate(questions):
                        st.markdown(f"**Q{i+1}: {q_data['q']}**")
                        st.info(f"Correct Answer: {q_data['opts'][q_data['ans']]}")
                        st.info(f"Explanation: {q_data['exp']}")

    # ---------- RETURN TO DASHBOARD BUTTON ----------
    st.markdown("---")
    if st.button("🏠 Return to Dashboard", key="return_dashboard"):
        st.session_state.page = "dashboard"