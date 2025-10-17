import random
import pandas as pd

# Sample names
first_names = ["Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Jamie", "Avery", "Cameron", "Drew",
               "Jesse", "Reese", "Quinn", "Blake", "Dakota", "Logan", "Harper", "Peyton", "Rowan", "Sydney"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia", "Rodriguez", "Wilson",
              "Martinez", "Anderson", "Taylor", "Thomas", "Hernandez", "Moore", "Martin", "Jackson", "Thompson", "White"]

# Question bank
questions = {
    "Python": {
        "Q1": ("Beginner", "Operator Precedence"),
        "Q2": ("Beginner", "Functions"),
        "Q3": ("Beginner", "Data Types - Lists"),
        "Q4": ("Beginner", "Built-in Functions"),
        "Q5": ("Beginner", "Variables"),
        "Q6": ("Intermediate", "String Slicing"),
        "Q7": ("Intermediate", "Data Types - Tuples"),
        "Q8": ("Intermediate", "Booleans"),
        "Q9": ("Intermediate", "*args"),
        "Q10": ("Intermediate", "Modules - re"),
        "Q11": ("Advanced", "Decorators"),
        "Q12": ("Advanced", "Generators - yield"),
        "Q13": ("Advanced", "Libraries - Pandas"),
        "Q14": ("Advanced", "Lambda Functions"),
        "Q15": ("Advanced", "__init__.py"),
    },
    "C++": {
        "Q1": ("Beginner", "Header Files"),
        "Q2": ("Beginner", "Operators - Modulo"),
        "Q3": ("Beginner", "Classes"),
        "Q4": ("Beginner", "Access Specifiers"),
        "Q5": ("Beginner", "Loops"),
        "Q6": ("Intermediate", "Pointers"),
        "Q7": ("Intermediate", "Memory Management"),
        "Q8": ("Intermediate", "Function Overloading"),
        "Q9": ("Intermediate", "Operators - Dereference"),
        "Q10": ("Intermediate", "Sizeof Operator"),
        "Q11": ("Advanced", "STL"),
        "Q12": ("Advanced", "Templates"),
        "Q13": ("Advanced", "Polymorphism"),
        "Q14": ("Advanced", "Virtual Functions"),
        "Q15": ("Advanced", "Arrays"),
    },
    "Java": {
        "Q1": ("Beginner", "Classes"),
        "Q2": ("Beginner", "Default Values"),
        "Q3": ("Beginner", "Main Method"),
        "Q4": ("Beginner", "Arithmetic Operators"),
        "Q5": ("Beginner", "Inheritance"),
        "Q6": ("Intermediate", "Interfaces"),
        "Q7": ("Intermediate", "Final Keyword"),
        "Q8": ("Intermediate", "Exception Handling"),
        "Q9": ("Intermediate", "Collections - List"),
        "Q10": ("Intermediate", "Math Class"),
        "Q11": ("Advanced", "Multithreading"),
        "Q12": ("Advanced", "JVM"),
        "Q13": ("Advanced", "Garbage Collection"),
        "Q14": ("Advanced", "Synchronized Keyword"),
        "Q15": ("Advanced", "String Class"),
    }
}

# Correct answers
correct_answers = {f"Q{i}": 1 for i in range(1, 16)}

# Generate students
languages = list(questions.keys())
levels_distribution = ["Weak"] * 30 + ["Medium"] * 40 + ["Pro"] * 30
random.shuffle(levels_distribution)

students = []

for i in range(1, 101):
    student_id = f"S{i:03}"
    full_name = f"{random.choice(first_names)} {random.choice(last_names)}"
    language = random.choice(languages)
    assigned_level = levels_distribution[i - 1]

    correct_count = {
        "Weak": random.randint(0, 7),
        "Medium": random.randint(9, 12),
        "Pro": random.randint(13, 15)
    }[assigned_level]

    all_questions = list(questions[language].keys())
    correct_questions = set(random.sample(all_questions, correct_count))

    student_answers = {}
    for q in all_questions:
        if q in correct_questions:
            student_answers[q] = correct_answers[q]
        else:
            wrong_options = [opt for opt in [1, 2, 3, 4] if opt != correct_answers[q]]
            student_answers[q] = random.choice(wrong_options)

    score = 0
    wrong_topics = []
    for q, (level, topic) in questions[language].items():
        if student_answers[q] == correct_answers[q]:
            score += 5 if level == "Beginner" else 7 if level == "Intermediate" else 8
        else:
            wrong_topics.append(topic)

    if score < 55:
        final_level = "Weak"
        learning_path = (
            "Focus on Basics:\n"
            "- Variables\n- Data Types\n- Control Structures\n- Functions\n"
            f"- Improve on: {', '.join(wrong_topics)}"
        )
    elif score <= 75:
        final_level = "Medium"
        learning_path = (
            "Intermediate Topics:\n"
            "- OOP Concepts\n- Collections\n- File Handling\n- Modules\n"
            f"- Improve on: {', '.join(wrong_topics)}"
        )
    else:
        final_level = "Pro"
        learning_path = (
            "Advanced Topics:\n"
            "- Decorators / Multithreading\n- Memory Management\n- STL / JVM\n"
            f"- Improve on: {', '.join(wrong_topics)}"
        )

    students.append({
        "Student ID": student_id,
        "Name": full_name,
        "Language": language,
        "Score": score,
        "Level": final_level,
        "Mistake Topics": ", ".join(set(wrong_topics)),
        "Learning Path": learning_path
    })

# Convert to DataFrame and export
df_final_report = pd.DataFrame(students)
df_final_report.to_csv("student_performance_report.csv", index=False)
print("✅ Report generated and saved as 'student_performance_report.csv'")
