import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta
import base64

# ---------- Student and Question Setup ----------
first_names = ["Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Jamie", "Avery", "Cameron", "Drew",
               "Jesse", "Reese", "Quinn", "Blake", "Dakota", "Logan", "Harper", "Peyton", "Rowan", "Sydney"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia", "Rodriguez", "Wilson",
              "Martinez", "Anderson", "Taylor", "Thomas", "Hernandez", "Moore", "Martin", "Jackson", "Thompson", "White"]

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

correct_answers = {f"Q{i}": 1 for i in range(1, 16)}

# ---------- Mock questions for topics ----------
mock_questions = {
    # Python Topics
    "Operator Precedence": [
        "What is the output of 3 + 4 * 2?",
        "Which operator has higher precedence: '+' or '*'?",
        "What does the expression 5 + 3 ** 2 evaluate to?",
        "Explain how parentheses affect operator precedence.",
        "What is the precedence order for arithmetic operators in Python?",
        "How does the '//' operator differ from '/' in Python?",
        "What happens if you mix bitwise and arithmetic operators in an expression?",
    ],
    "Functions": [
        "How do you define a function in Python?",
        "What is the purpose of the 'return' statement?",
        "Explain the difference between positional and keyword arguments.",
        "What does *args do in a function definition?",
        "What is a lambda function?",
        "How can you set default values for function parameters?",
        "Explain the concept of recursion with an example.",
    ],
    "Data Types - Lists": [
        "How do you create a list in Python?",
        "How can you access the last element of a list?",
        "What methods can be used to add items to a list?",
        "Explain list slicing with examples.",
        "How do you remove an element from a list?",
        "How can you iterate through a list?",
        "What is the difference between lists and tuples?",
    ],
    "Built-in Functions": [
        "Name 5 common built-in functions in Python and their uses.",
        "How do you use the 'len()' function?",
        "What does the 'map()' function do?",
        "Explain the use of the 'filter()' function with an example.",
        "How does 'zip()' work?",
        "What is the purpose of the 'sorted()' function?",
        "How do you convert data types using built-in functions?",
    ],
    "Variables": [
        "How do you assign a value to a variable?",
        "Are variable names case-sensitive in Python?",
        "Can you reassign a variable to a different data type?",
        "What is a global variable?",
        "Explain variable scope in Python.",
        "What happens if you use a variable before assigning it?",
        "How do you delete a variable?",
    ],
    "String Slicing": [
        "What is string slicing in Python?",
        "How do you extract the first 5 characters of a string?",
        "Explain negative indexing in string slicing.",
        "How do you reverse a string using slicing?",
        "What happens if you omit the start or end index in slicing?",
        "How do you get every second character from a string?",
        "Can you slice a string with a step size of 3?",
    ],
    "Data Types - Tuples": [
        "How do you create a tuple?",
        "Can you modify a tuple after creation?",
        "What is the difference between a tuple and a list?",
        "How do you access elements in a tuple?",
        "Explain tuple unpacking with an example.",
        "How do you create a tuple with one element?",
        "What are the use cases of tuples over lists?",
    ],
    "Booleans": [
        "What are Boolean values in Python?",
        "How do you use Boolean operators like and, or, and not?",
        "What is the result of 'True and False'?",
        "How do comparison operators return Boolean values?",
        "Explain truthy and falsy values in Python.",
        "How can Booleans be converted to integers?",
        "How do you check if a variable is True or False?",
    ],
    "*args": [
        "What does *args mean in function definitions?",
        "How do you use *args to accept multiple positional arguments?",
        "Can you combine *args with other parameters?",
        "How is *args different from **kwargs?",
        "Show an example of summing numbers using *args.",
        "How do you pass a list as *args to a function?",
        "Can you use *args in lambda functions?",
    ],
    "Modules - re": [
        "What is the purpose of the 're' module?",
        "How do you use 're.match()' and 're.search()'?",
        "What is a regular expression?",
        "Explain the use of character classes in regex.",
        "How do you find all matches using 're.findall()'?",
        "How do you replace parts of a string using regex?",
        "What do metacharacters like '^' and '$' mean in regex?",
    ],
    "Decorators": [
        "What is a decorator in Python?",
        "How do you define a simple decorator?",
        "Explain how decorators modify function behavior.",
        "Can you stack multiple decorators?",
        "What is the use of '@' syntax for decorators?",
        "Show an example of a decorator that logs function calls.",
        "How do decorators work with functions that have arguments?",
    ],
    "Generators - yield": [
        "What is a generator in Python?",
        "How does the 'yield' keyword work?",
        "What are the advantages of using generators?",
        "Show an example of a generator function.",
        "How do you iterate over a generator?",
        "Can you convert a generator to a list?",
        "Explain the difference between return and yield.",
    ],
    "Libraries - Pandas": [
        "What is Pandas used for?",
        "How do you create a DataFrame?",
        "How do you read data from a CSV file using Pandas?",
        "How can you select rows and columns in a DataFrame?",
        "Explain how to filter data in Pandas.",
        "How do you add or remove columns in a DataFrame?",
        "What is the use of groupby in Pandas?",
    ],
    "Lambda Functions": [
        "What is a lambda function?",
        "How do you write a lambda to add two numbers?",
        "Can lambda functions have multiple arguments?",
        "What is the use of lambda in sorting?",
        "How do you use lambda with map()?",
        "Explain the difference between lambda and regular functions.",
        "Can lambda functions contain multiple expressions?",
    ],
    "__init__.py": [
        "What is the purpose of __init__.py in Python?",
        "How does __init__.py affect Python packages?",
        "Can __init__.py contain code?",
        "Explain how __init__.py helps with package imports.",
        "What happens if __init__.py is missing in a package folder?",
        "Can you have an empty __init__.py?",
        "How do you import modules from a package with __init__.py?",
    ],

    # C++ Topics
    "Header Files": [
        "What is a header file in C++?",
        "How do you include a header file in your program?",
        "What is the difference between #include <...> and #include \"...\"?",
        "Why are header guards used?",
        "Can you create your own header files?",
        "What kind of declarations go into header files?",
        "How does including the same header multiple times cause issues?",
    ],
    "Operators - Modulo": [
        "What does the modulo operator (%) do?",
        "What is the result of 10 % 3?",
        "Can the modulo operator be used with negative numbers?",
        "How is modulo different from division?",
        "Is there a modulo operator for floating-point numbers in C++?",
        "Explain practical uses of the modulo operator.",
        "What happens if you use modulo with zero?",
    ],
    "Classes": [
        "What is a class in C++?",
        "How do you declare a class?",
        "What is the difference between a class and a struct?",
        "How do you create an object of a class?",
        "What are member variables and member functions?",
        "How do you define a constructor?",
        "Explain access specifiers in a class.",
    ],
    "Access Specifiers": [
        "What are access specifiers in C++?",
        "Explain public, private, and protected access.",
        "How does access control affect class inheritance?",
        "Can private members be accessed outside the class?",
        "What is the default access specifier in a class?",
        "How do friend functions relate to access specifiers?",
        "Explain the use of access specifiers in encapsulation.",
    ],
    "Loops": [
        "What types of loops are available in C++?",
        "How do you write a for loop?",
        "Explain the syntax of a while loop.",
        "What is the difference between while and do-while loops?",
        "Can loops be nested?",
        "How do you exit a loop prematurely?",
        "Explain infinite loops and how to avoid them.",
    ],
    "Pointers": [
        "What is a pointer?",
        "How do you declare a pointer?",
        "How do you get the address of a variable?",
        "What does the dereference operator (*) do?",
        "Can pointers be null?",
        "How do you use pointers with arrays?",
        "Explain pointer arithmetic.",
    ],
    "Memory Management": [
        "What is dynamic memory allocation?",
        "How do you allocate memory using new?",
        "How do you free memory using delete?",
        "What is a memory leak?",
        "Explain the difference between stack and heap memory.",
        "What are smart pointers?",
        "How do you avoid dangling pointers?",
    ],
    "Function Overloading": [
        "What is function overloading?",
        "How do you overload a function?",
        "Can you overload functions by return type alone?",
        "How does the compiler decide which overloaded function to call?",
        "Give an example of overloaded functions.",
        "What happens with default parameters and overloading?",
        "Explain the benefits of function overloading.",
    ],
    "Operators - Dereference": [
        "What does the dereference operator (*) do?",
        "How do you dereference a pointer?",
        "What happens if you dereference a null pointer?",
        "How does dereferencing differ from referencing?",
        "Can you modify the value pointed to by a pointer?",
        "Explain pointer to pointer with examples.",
        "How is dereferencing used with dynamic memory?",
    ],
    "Sizeof Operator": [
        "What does the sizeof operator do?",
        "How do you use sizeof with variables?",
        "Is sizeof evaluated at compile time or runtime?",
        "What is the size of basic data types like int and char?",
        "Can sizeof be used with arrays?",
        "How does sizeof behave with pointers?",
        "Explain any platform dependency of sizeof.",
    ],
    "STL": [
        "What is the Standard Template Library (STL)?",
        "Name some commonly used STL containers.",
        "What is a vector and how is it different from an array?",
        "How do you insert elements into an STL list?",
        "Explain the use of iterators in STL.",
        "What is the difference between map and unordered_map?",
        "How do algorithms like sort work with STL containers?",
    ],
    "Templates": [
        "What are templates in C++?",
        "How do you declare a function template?",
        "What is a class template?",
        "Explain template specialization.",
        "Can templates be overloaded?",
        "How do templates support generic programming?",
        "Give an example of a template function.",
    ],
    "Polymorphism": [
        "What is polymorphism?",
        "Explain compile-time vs runtime polymorphism.",
        "How do virtual functions enable polymorphism?",
        "What is a pure virtual function?",
        "How do you achieve polymorphism with pointers?",
        "What is the use of the 'override' keyword?",
        "Explain polymorphism with a real-world example.",
    ],
    "Virtual Functions": [
        "What are virtual functions?",
        "Why are virtual functions used?",
        "How do virtual functions enable dynamic dispatch?",
        "What happens if a base class function is not virtual?",
        "Can constructors be virtual?",
        "Explain the concept of virtual tables (vtable).",
        "How do virtual destructors work?",
    ],
    "Arrays": [
        "How do you declare an array in C++?",
        "How is array size determined?",
        "How do you access elements of an array?",
        "What is the difference between arrays and pointers?",
        "Can you pass arrays to functions?",
        "Explain multi-dimensional arrays.",
        "What are the limitations of arrays?",
    ],

    # Java Topics
    "Classes": [
        "What is a class in Java?",
        "How do you declare a class?",
        "What is the difference between class and object?",
        "What is the syntax for creating an object?",
        "Explain class members: variables and methods.",
        "What is a constructor?",
        "Can you have multiple constructors?",
    ],
    "Default Values": [
        "What are default values for data types in Java?",
        "What is the default value of an int?",
        "What is the default value of a boolean?",
        "Do local variables have default values?",
        "What happens if you use a variable without initialization?",
        "Explain the difference between default and null values.",
        "How do default values affect object fields?",
    ],
    "Main Method": [
        "What is the signature of the main method?",
        "Why is main method static?",
        "Can a Java program run without a main method?",
        "What arguments does main take?",
        "Can you overload the main method?",
        "Explain the role of main in program execution.",
        "What happens if main throws an exception?",
    ],
    "Arithmetic Operators": [
        "What are the arithmetic operators in Java?",
        "How does integer division work?",
        "What is the result of 5 % 2?",
        "Explain operator precedence with examples.",
        "What happens when dividing by zero?",
        "How do increment and decrement operators work?",
        "Explain compound assignment operators.",
    ],
    "Inheritance": [
        "What is inheritance in Java?",
        "How do you extend a class?",
        "Can Java support multiple inheritance?",
        "What is the role of the 'super' keyword?",
        "Explain method overriding.",
        "What is polymorphism in the context of inheritance?",
        "How does Java handle constructors in inheritance?",
    ],
    "Interfaces": [
        "What is an interface?",
        "How do interfaces differ from abstract classes?",
        "Can interfaces have default methods?",
        "What is the syntax to implement an interface?",
        "Can a class implement multiple interfaces?",
        "Explain functional interfaces.",
        "How are interfaces used for polymorphism?",
    ],
    "Final Keyword": [
        "What does the final keyword mean for variables?",
        "Can you override a final method?",
        "Can a class be declared final?",
        "Explain final with method parameters.",
        "How does final affect inheritance?",
        "Can you reassign a final variable?",
        "What is a blank final variable?",
    ],
    "Exception Handling": [
        "What is exception handling?",
        "How do you write a try-catch block?",
        "What is the difference between checked and unchecked exceptions?",
        "What is a finally block?",
        "How do you throw an exception?",
        "Explain custom exceptions.",
        "What is the use of throws keyword?",
    ],
    "Collections - List": [
        "What is the List interface?",
        "Name some classes that implement List.",
        "How do you add and remove elements from a List?",
        "What is the difference between ArrayList and LinkedList?",
        "How do you iterate over a List?",
        "Explain List sorting.",
        "Can Lists contain duplicate elements?",
    ],
    "Math Class": [
        "What is the Math class used for?",
        "How do you generate random numbers?",
        "Explain Math.sqrt() with an example.",
        "How do you round numbers using Math?",
        "What does Math.abs() do?",
        "How do you calculate power using Math.pow()?",
        "What are other useful methods in Math class?",
    ],
    "Multithreading": [
        "What is multithreading?",
        "How do you create a thread?",
        "Explain Runnable interface.",
        "What is the difference between start() and run()?",
        "How do you synchronize threads?",
        "What are thread states?",
        "Explain deadlock with an example.",
    ],
    "JVM": [
        "What is the JVM?",
        "How does JVM execute Java code?",
        "What is bytecode?",
        "Explain the role of JVM in platform independence.",
        "What is the garbage collector?",
        "How does JVM manage memory?",
        "What are JVM options?",
    ],
    "Garbage Collection": [
        "What is garbage collection?",
        "How does Java perform garbage collection?",
        "What is a finalize() method?",
        "Can you force garbage collection?",
        "What are memory leaks in Java?",
        "Explain reachability analysis.",
        "How can you monitor garbage collection?",
    ],
    "Synchronized Keyword": [
        "What does synchronized mean?",
        "How do you synchronize a method?",
        "What is a synchronized block?",
        "Why is synchronization important in multithreading?",
        "Can static methods be synchronized?",
        "Explain intrinsic locks (monitor locks).",
        "What are deadlocks in synchronization?",
    ],
    "String Class": [
        "How do you create a String?",
        "What is the difference between String and StringBuilder?",
        "How do you concatenate strings?",
        "Explain string immutability.",
        "How do you compare strings?",
        "What are common String methods?",
        "How do you convert other types to String?",
    ],
}
# ---------- Manual W3Schools URLs ----------
w3schools_topic_urls = {
    "Python": {
        "Operator Precedence": "https://www.w3schools.com/python/gloss_python_operator_precedence.asp",
        "Functions": "https://www.w3schools.com/python/python_functions.asp",
        "Data Types - Lists": "https://www.w3schools.com/python/python_lists.asp",
        "Data Types - Tuples": "https://www.w3schools.com/python/python_tuples.asp",
        "Booleans": "https://www.w3schools.com/python/python_booleans.asp",
        "Variables": "https://www.w3schools.com/python/python_variables.asp",
        "*args": "https://www.w3schools.com/python/gloss_python_args.asp",
        "Modules - re": "https://www.w3schools.com/python/python_regex.asp",
        "Libraries - Pandas": "https://www.w3schools.com/python/pandas/default.asp",
        "__init__.py": "https://www.w3schools.com/python/gloss_python_init.asp",
        "Lambda Functions": "https://www.w3schools.com/python/python_lambda.asp",
        "Generators - yield": "https://www.w3schools.com/python/python_generators.asp",
        "Decorators": "https://realpython.com/primer-on-python-decorators/",  # external link
        "Built-in Functions": "https://www.w3schools.com/python/python_ref_functions.asp",
        "String Slicing": "https://www.w3schools.com/python/python_strings_slicing.asp",
    },
    "Java": {
        "Classes": "https://www.w3schools.com/java/java_classes.asp",
        "Default Values": "https://www.w3schools.com/java/java_default_values.asp",
        "Main Method": "https://www.w3schools.com/java/java_methods.asp",
        "Arithmetic Operators": "https://www.w3schools.com/java/java_operators.asp",
        "Inheritance": "https://www.w3schools.com/java/java_inheritance.asp",
        "Interfaces": "https://www.w3schools.com/java/java_interface.asp",
        "Final Keyword": "https://www.w3schools.com/java/ref_keyword_final.asp",
        "Exception Handling": "https://www.w3schools.com/java/java_try_catch.asp",
        "Collections - List": "https://www.w3schools.com/java/java_arraylist.asp",
        "Math Class": "https://www.w3schools.com/java/ref_math.asp",
        "Multithreading": "https://www.w3schools.com/java/java_threads.asp",
        "JVM": "https://www.w3schools.com/java/java_jvm.asp",
        "Garbage Collection": "https://www.w3schools.com/java/java_gc.asp",
        "Synchronized Keyword": "https://www.w3schools.com/java/ref_keyword_synchronized.asp",
        "String Class": "https://www.w3schools.com/java/java_strings.asp",
    },
    "C++": {
        "Header Files": "https://www.w3schools.com/cpp/cpp_header_files.asp",
        "Operators - Modulo": "https://www.w3schools.com/cpp/cpp_operators.asp",
        "Classes": "https://www.w3schools.com/cpp/cpp_classes.asp",
        "Access Specifiers": "https://www.w3schools.com/cpp/cpp_access_specifiers.asp",
        "Loops": "https://www.w3schools.com/cpp/cpp_for_loop.asp",
        "Pointers": "https://www.w3schools.com/cpp/cpp_pointers.asp",
        "Memory Management": "https://www.w3schools.com/cpp/cpp_memory_management.asp",
        "Function Overloading": "https://www.w3schools.com/cpp/cpp_function_overloading.asp",
        "Operators - Dereference": "https://www.w3schools.com/cpp/cpp_operators.asp",
        "Sizeof Operator": "https://www.w3schools.com/cpp/cpp_sizeof.asp",
        "STL": "https://www.w3schools.com/cpp/cpp_stl.asp",
        "Templates": "https://www.w3schools.com/cpp/cpp_templates.asp",
        "Polymorphism": "https://www.w3schools.com/cpp/cpp_polymorphism.asp",
        "Virtual Functions": "https://www.w3schools.com/cpp/cpp_virtual_functions.asp",
        "Arrays": "https://www.w3schools.com/cpp/cpp_arrays.asp",
    }
}

# ---------- Helper functions ----------
def get_w3schools_url(language, topic):
    return w3schools_topic_urls.get(language, {}).get(topic, "https://www.w3schools.com/")

def generate_students(num_students=100):
    languages = list(questions.keys())
    levels_distribution = ["Weak"] * 30 + ["Medium"] * 40 + ["Pro"] * 30
    random.shuffle(levels_distribution)

    students = []

    for i in range(1, num_students + 1):
        student_id = f"S{i:03}"
        full_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        language = random.choice(languages)
        level_tag = levels_distribution[i - 1]

        correct_count = {
            "Weak": random.randint(0, 7),
            "Medium": random.randint(9, 12),
            "Pro": random.randint(13, 15)
        }[level_tag]

        all_qs = list(questions[language].keys())
        correct_qs = set(random.sample(all_qs, correct_count))
        student_answers = {
            q: correct_answers[q] if q in correct_qs else random.choice([opt for opt in [1, 2, 3, 4] if opt != correct_answers[q]])
            for q in all_qs
        }

        score = 0
        wrong_topics = []
        wrong_qs = []
        for q, (lvl, topic) in questions[language].items():
            if student_answers[q] == correct_answers[q]:
                score += 5 if lvl == "Beginner" else 7 if lvl == "Intermediate" else 8
            else:
                wrong_topics.append(topic)
                wrong_qs.append(f"{q} ({topic})")

        # Determine level and duration (learning schedule)
        if score < 55:
            level = "Weak"
            duration = 21  # 3 weeks
            extra_levels = ["Intermediate", "Advanced"]
        elif score <= 75:
            level = "Medium"
            duration = 14  # 2 weeks
            extra_levels = ["Advanced"]
        else:
            level = "Pro"
            duration = 7  # 1 week
            extra_levels = ["Advanced"]

        mistake_topics = set(wrong_topics)
        extra_topics = {
            topic for qid, (lvl, topic) in questions[language].items() if lvl in extra_levels
        }
        recommended_topics = sorted(mistake_topics.union(extra_topics))

        learning_links = [
            f"[{topic}]({get_w3schools_url(language, topic)})"
            for topic in recommended_topics
        ]

        # Schedule dates
        start = datetime.today()
        end = start + timedelta(days=duration)
        schedule = f"{start.strftime('%d %b %Y')} → {end.strftime('%d %b %Y')}"

        students.append({
            "Student ID": student_id,
            "Name": full_name,
            "Language": language,
            "Score": score,
            "Level": level,
            "Schedule": schedule,
            "Mistake Topics": ", ".join(mistake_topics),
            "Learning Path": learning_links,
            "Mistake Topics List": list(mistake_topics),
            "Wrong Questions": ", ".join(wrong_qs),
        })

    return pd.DataFrame(students)

def create_report_text(student):
    lines = [
        f"Student ID: {student['Student ID']}",
        f"Name: {student['Name']}",
        f"Language: {student['Language']}",
        f"Score: {student['Score']} / 100",
        f"Level: {student['Level']}",
        f"Learning Schedule: {student['Schedule']}",
        "",
        f"Mistake Topics: {student['Mistake Topics'] if student['Mistake Topics'] else 'None'}",
        f"Wrong Questions: {student['Wrong Questions'] if student['Wrong Questions'] else 'None'}",
        "",
        "Recommended Learning Path:",
    ]
    if not student["Mistake Topics List"]:
        lines.append("No mistakes found! Great job!")
    else:
        for topic in student["Mistake Topics List"]:
            lines.append(f"- {topic}: {get_w3schools_url(student['Language'], topic)}")
    return "\n".join(lines)

def get_text_file_download_link(text, filename):
    b64 = base64.b64encode(text.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="{filename}">📥 Download Report (.txt)</a>'
    return href

# ---------- Streamlit UI ----------
st.title("Student Performance Report and Learning Schedule")

df = generate_students(100)

st.subheader("Students Overview")
st.dataframe(df[["Student ID", "Name", "Language", "Score", "Level", "Schedule"]])

# Select student
student_id = st.selectbox("Select Student ID to view detailed report", df["Student ID"])

if student_id:
    student = df[df["Student ID"] == student_id].iloc[0]

    st.markdown(f"### Detailed Report for {student['Name']} ({student['Student ID']})")
    st.write(f"**Language:** {student['Language']}")
    st.write(f"**Score:** {student['Score']} / 100")
    st.write(f"**Level:** {student['Level']}")
    st.write(f"**Learning Schedule:** {student['Schedule']}")

    st.write("**Mistake Topics:**")
    if student["Mistake Topics"]:
        st.write(student["Mistake Topics"])
    else:
        st.write("No mistakes found!")

    st.write("**Learning Path with URLs:**")
    if student["Learning Path"]:
        for link in student["Learning Path"]:
            st.markdown(link)
    else:
        st.write("No recommended topics, great job!")

    # Download report as .txt
    report_text = create_report_text(student)
    st.markdown(get_text_file_download_link(report_text, f"Report_{student_id}.txt"), unsafe_allow_html=True)

    # Show mock questions for each mistake topic
    if student["Mistake Topics List"]:
        st.write("---")
        st.write("### Sample Questions for Mistake Topics")
        for topic in student["Mistake Topics List"]:
            st.markdown(f"**{topic}**")
            questions_for_topic = mock_questions.get(topic, ["No sample questions available."])
            for q in questions_for_topic:
                st.write(f"- {q}")
            st.write("")
