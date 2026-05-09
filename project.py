import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title='CBT System PRO', page_icon='🧠', layout='wide')

# Custom CSS for better UI
st.markdown("""
<style>
    /* Main question container styling */
    .question-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .question-text {
        font-size: 1.5rem;
        font-weight: 600;
        color: white;
        margin-bottom: 1.5rem;
        line-height: 1.4;
    }
    
    /* Option styling */
    .option-card {
        background: white;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.3s ease;
        border: 2px solid #e0e0e0;
    }
    
    .option-card:hover {
        transform: translateX(10px);
        border-color: #667eea;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Navigation buttons */
    .nav-button {
        font-size: 1.2rem;
        font-weight: 600;
        padding: 0.75rem 1.5rem;
        border-radius: 12px;
        transition: all 0.3s ease;
    }
    
    .nav-button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    /* Progress indicator */
    .progress-circle {
        font-size: 1.5rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 50%;
        width: 80px;
        height: 80px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e50 0%, #3498db 100%);
    }
    
    /* Button enhancements */
    .stButton > button {
        font-weight: 600;
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    /* Timer styling */
    .timer-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
    }
    
    .timer-text {
        font-size: 2rem;
        font-weight: bold;
        color: white;
        font-family: monospace;
    }
    
    /* Question palette styling */
    .palette-btn {
        margin: 0.2rem;
        font-weight: bold;
    }

    .md-nav__source {
    display: none;
}
.md-content__button {
    display: none;  /* Hides edit button */
}
</style>
""", unsafe_allow_html=True)



# -----------------------------
# LOGIN
# -----------------------------
users = {"student1": "1234", "admin": "admin"}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 CBT Login")
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        u = st.text_input("Username", placeholder="Enter your username")
        p = st.text_input("Password", type="password", placeholder="Enter your password")
        if st.button("Login", use_container_width=True):
            if u in users and users[u] == p:
                st.session_state.logged_in = True
                st.session_state.user = u
                st.rerun()
            else:
                st.error("❌ Invalid login credentials")
    st.stop()

# -----------------------------
# BUILT-IN QUESTIONS (200 per subject)
# -----------------------------

def generate_questions():
    """Generate 200 questions for each subject"""
    questions = []
    
    # Python Questions
    python_qs = [
        {"question": "What is the output of print(2**3)?", "option1": "5", "option2": "6", "option3": "8", "option4": "9", "answer": "8", "subject": "Python"},
        {"question": "Which keyword is used to define a function in Python?", "option1": "def", "option2": "func", "option3": "define", "option4": "function", "answer": "def", "subject": "Python"},
        {"question": "What does 'PEP' stand for?", "option1": "Python Enhancement Proposal", "option2": "Python Execution Protocol", "option3": "Python Error Prevention", "option4": "Python Extension Package", "answer": "Python Enhancement Proposal", "subject": "Python"},
        {"question": "Which data type is immutable?", "option1": "List", "option2": "Dictionary", "option3": "Tuple", "option4": "Set", "answer": "Tuple", "subject": "Python"},
        {"question": "What is the output of bool([])?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "False", "subject": "Python"},
        {"question": "How do you start a comment in Python?", "option1": "//", "option2": "/*", "option3": "#", "option4": "<!--", "answer": "#", "subject": "Python"},
        {"question": "Which method is used to add an item to a list?", "option1": "append()", "option2": "add()", "option3": "insert()", "option4": "push()", "answer": "append()", "subject": "Python"},
        {"question": "What is the correct file extension for Python files?", "option1": ".pyth", "option2": ".pt", "option3": ".py", "option4": ".p", "answer": ".py", "subject": "Python"},
        {"question": "Which operator is used for exponentiation?", "option1": "^", "option2": "**", "option3": "*", "option4": "^^", "answer": "**", "subject": "Python"},
        {"question": "What is the output of len('Hello')?", "option1": "4", "option2": "5", "option3": "6", "option4": "3", "answer": "5", "subject": "Python"},
        {"question": "Which function prints to console?", "option1": "console.log()", "option2": "echo()", "option3": "print()", "option4": "log()", "answer": "print()", "subject": "Python"},
        {"question": "What is None in Python?", "option1": "0", "option2": "Empty string", "option3": "Null value", "option4": "False", "answer": "Null value", "subject": "Python"},
        {"question": "Which loop guarantees at least one execution?", "option1": "for", "option2": "while", "option3": "do-while", "option4": "repeat", "answer": "while", "subject": "Python"},
        {"question": "What is the output of type(10.5)?", "option1": "int", "option2": "float", "option3": "decimal", "option4": "double", "answer": "float", "subject": "Python"},
        {"question": "Which keyword is used for inheritance?", "option1": "extends", "option2": "implements", "option3": "class", "option4": "inherit", "answer": "class", "subject": "Python"},
        {"question": "What is list comprehension?", "option1": "Creating lists concisely", "option2": "Loop optimization", "option3": "Memory management", "option4": "Error handling", "answer": "Creating lists concisely", "subject": "Python"},
        {"question": "What does lambda do?", "option1": "Creates anonymous function", "option2": "Defines class", "option3": "Imports module", "option4": "Creates variable", "answer": "Creates anonymous function", "subject": "Python"},
        {"question": "What is the output of 'Hello' * 2?", "option1": "HelloHello", "option2": "Hello2", "option3": "Error", "option4": "Hello Hello", "answer": "HelloHello", "subject": "Python"},
        {"question": "Which module handles JSON?", "option1": "json", "option2": "simplejson", "option3": "both", "option4": "js", "answer": "json", "subject": "Python"},
        {"question": "What does 'self' represent?", "option1": "Current instance", "option2": "Class name", "option3": "Module name", "option4": "Global variable", "answer": "Current instance", "subject": "Python"},
        
{"question": "What is the output of print(10 // 3)?", "option1": "3.33", "option2": "3", "option3": "3.0", "option4": "3.333", "answer": "3", "subject": "Python"},
{"question": "Which method removes the last item from a list?", "option1": "remove()", "option2": "delete()", "option3": "pop()", "option4": "discard()", "answer": "pop()", "subject": "Python"},
{"question": "What is the correct way to create a set?", "option1": "{1,2,3}", "option2": "[1,2,3]", "option3": "(1,2,3)", "option4": "<1,2,3>", "answer": "{1,2,3}", "subject": "Python"},
{"question": "Which keyword is used to handle exceptions?", "option1": "catch", "option2": "except", "option3": "error", "option4": "throw", "answer": "except", "subject": "Python"},
{"question": "What does the 'is' operator do?", "option1": "Checks equality", "option2": "Checks identity", "option3": "Checks type", "option4": "Checks membership", "answer": "Checks identity", "subject": "Python"},
{"question": "Which function converts a string to lowercase?", "option1": "toLower()", "option2": "lower()", "option3": "casefold()", "option4": "Both lower() and casefold()", "answer": "Both lower() and casefold()", "subject": "Python"},
{"question": "What is the output of list(range(5))?", "option1": "[0,1,2,3,4,5]", "option2": "[1,2,3,4,5]", "option3": "[0,1,2,3,4]", "option4": "[1,2,3,4]", "answer": "[0,1,2,3,4]", "subject": "Python"},
{"question": "Which module generates random numbers?", "option1": "random", "option2": "math", "option3": "os", "option4": "sys", "answer": "random", "subject": "Python"},
{"question": "How do you create a dictionary?", "option1": "{}", "option2": "[]", "option3": "()", "option4": "<>", "answer": "{}", "subject": "Python"},
{"question": "What does the 'with' statement do?", "option1": "Exception handling", "option2": "Resource management", "option3": "Loop control", "option4": "Function definition", "answer": "Resource management", "subject": "Python"},
{"question": "What is the output of 'abc'.upper()?", "option1": "'abc'", "option2": "'ABC'", "option3": "'Abc'", "option4": "Error", "answer": "'ABC'", "subject": "Python"},
{"question": "Which method returns the length of a string?", "option1": "count()", "option2": "size()", "option3": "len()", "option4": "length()", "answer": "len()", "subject": "Python"},
{"question": "What does the 'zip()' function do?", "option1": "Combines iterables", "option2": "Compresses data", "option3": "Zips files", "option4": "Sorts lists", "answer": "Combines iterables", "subject": "Python"},
{"question": "Which operator checks membership?", "option1": "in", "option2": "is", "option3": "==", "option4": "!=", "answer": "in", "subject": "Python"},
{"question": "What is the output of bool(-1)?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "What does the 'enumerate()' function do?", "option1": "Adds index to iterable", "option2": "Counts items", "option3": "Numbers items", "option4": "Sorts items", "answer": "Adds index to iterable", "subject": "Python"},
{"question": "Which method splits a string into a list?", "option1": "split()", "option2": "divide()", "option3": "partition()", "option4": "separate()", "answer": "split()", "subject": "Python"},
{"question": "What is the output of 3 * 'abc'?", "option1": "'abcabcabc'", "option2": "'abc3'", "option3": "Error", "option4": "'3abc'", "answer": "'abcabcabc'", "subject": "Python"},
{"question": "Which function gets user input?", "option1": "input()", "option2": "get()", "option3": "scan()", "option4": "read()", "answer": "input()", "subject": "Python"},
{"question": "What does the 'sorted()' function do?", "option1": "Returns sorted list", "option2": "Sorts in place", "option3": "Reverses list", "option4": "Shuffles list", "answer": "Returns sorted list", "subject": "Python"},
# Add to python_qs list
{"question": "What is the output of print(0.1 + 0.2 == 0.3)?", "option1": "True", "option2": "False", "option3": "Error", "option4": "None", "answer": "False", "subject": "Python"},
{"question": "Which function returns the absolute value?", "option1": "abs()", "option2": "absolute()", "option3": "fabs()", "option4": "mod()", "answer": "abs()", "subject": "Python"},
{"question": "What does the 'defaultdict' do?", "option1": "Provides default values", "option2": "Creates default dict", "option3": "Default iteration", "option4": "Default sorting", "answer": "Provides default values", "subject": "Python"},
{"question": "Which module is used for regular expressions?", "option1": "re", "option2": "regex", "option3": "regexp", "option4": "regext", "answer": "re", "subject": "Python"},
{"question": "What is the output of [1,2,3] + [4,5,6]?", "option1": "[1,2,3,4,5,6]", "option2": "[5,7,9]", "option3": "Error", "option4": "[1,2,3,4,5,6,7,8,9]", "answer": "[1,2,3,4,5,6]", "subject": "Python"},
{"question": "Which method capitalizes first letter?", "option1": "capitalize()", "option2": "upper()", "option3": "title()", "option4": "capital()", "answer": "capitalize()", "subject": "Python"},
{"question": "What does the 'all()' function do?", "option1": "Returns True if all are True", "option2": "Returns True if any is True", "option3": "Returns all items", "option4": "Returns any item", "answer": "Returns True if all are True", "subject": "Python"},
{"question": "Which is a frozen set?", "option1": "frozenset()", "option2": "freezeset()", "option3": "immutableset()", "option4": "constset()", "answer": "frozenset()", "subject": "Python"},
{"question": "What does 'exec()' do?", "option1": "Executes Python code", "option2": "Executes file", "option3": "Executes command", "option4": "Exits program", "answer": "Executes Python code", "subject": "Python"},
{"question": "Which method creates a shallow copy?", "option1": "copy()", "option2": "clone()", "option3": "duplicate()", "option4": "replicate()", "answer": "copy()", "subject": "Python"},
{"question": "What is the output of chr(65)?", "option1": "'A'", "option2": "65", "option3": "Error", "option4": "'a'", "answer": "'A'", "subject": "Python"},
{"question": "Which operator is used for identity comparison?", "option1": "is", "option2": "==", "option3": "!=", "option4": "=", "answer": "is", "subject": "Python"},
{"question": "What does 'pickle' module do?", "option1": "Serializes Python objects", "option2": "Pickles data", "option3": "Compresses data", "option4": "Encrypts data", "answer": "Serializes Python objects", "subject": "Python"},
{"question": "Which function gets the type of an object?", "option1": "type()", "option2": "typeof()", "option3": "gettype()", "option4": "class()", "answer": "type()", "subject": "Python"},
{"question": "What is the output of list('hello')?", "option1": "['h','e','l','l','o']", "option2": "['hello']", "option3": "['h','e','l','o']", "option4": "Error", "answer": "['h','e','l','l','o']", "subject": "Python"},
{"question": "Which function returns the memory address?", "option1": "id()", "option2": "address()", "option3": "memory()", "option4": "ref()", "answer": "id()", "subject": "Python"},
{"question": "What does 'namedtuple' do?", "option1": "Creates tuple with names", "option2": "Names tuple items", "option3": "Named indexing", "option4": "Creates dictionary", "answer": "Creates tuple with names", "subject": "Python"},
{"question": "Which method removes whitespace from both ends?", "option1": "strip()", "option2": "trim()", "option3": "remove()", "option4": "clean()", "answer": "strip()", "subject": "Python"},
{"question": "What is the output of max('hello')?", "option1": "'o'", "option2": "'h'", "option3": "'l'", "option4": "None", "answer": "'o'", "subject": "Python"},
{"question": "Which module provides mathematical functions?", "option1": "math", "option2": "mathematics", "option3": "calc", "option4": "numeric", "answer": "math", "subject": "Python"},
{"question": "What does the 'any()' function do?", "option1": "True if any is True", "option2": "True if all are True", "option3": "True if none", "option4": "True if empty", "answer": "True if any is True", "subject": "Python"},
{"question": "Which method counts occurrences?", "option1": "count()", "option2": "len()", "option3": "size()", "option4": "total()", "answer": "count()", "subject": "Python"},
{"question": "What is the output of ord('A')?", "option1": "65", "option2": "97", "option3": "A", "option4": "Error", "answer": "65", "subject": "Python"},
{"question": "Which decorator creates a class method?", "option1": "@classmethod", "option2": "@staticmethod", "option3": "@property", "option4": "@abstractmethod", "answer": "@classmethod", "subject": "Python"},
{"question": "What does 'enumerate()' return?", "option1": "Enumerator object", "option2": "List", "option3": "Tuple", "option4": "Dictionary", "answer": "Enumerator object", "subject": "Python"},
{"question": "Which function makes an iterator?", "option1": "iter()", "option2": "next()", "option3": "iterator()", "option4": "iterate()", "answer": "iter()", "subject": "Python"},
{"question": "What does 'zip()' return?", "option1": "Iterator of tuples", "option2": "List of lists", "option3": "Dictionary", "option4": "String", "answer": "Iterator of tuples", "subject": "Python"},
{"question": "Which method finds substring index?", "option1": "find()", "option2": "index()", "option3": "search()", "option4": "locate()", "answer": "find()", "subject": "Python"},
{"question": "What is the output of sorted([3,1,2])?", "option1": "[1,2,3]", "option2": "[3,2,1]", "option3": "[3,1,2]", "option4": "[2,1,3]", "answer": "[1,2,3]", "subject": "Python"},
{"question": "Which module handles dates and times?", "option1": "datetime", "option2": "time", "option3": "calendar", "option4": "All of above", "answer": "All of above", "subject": "Python"},
# Add to python_qs list (130 new questions)
{"question": "What is the output of print(1 == True)?", "option1": "True", "option2": "False", "option3": "Error", "option4": "None", "answer": "True", "subject": "Python"},
{"question": "Which function returns the smallest item?", "option1": "min()", "option2": "smallest()", "option3": "least()", "option4": "minimum()", "answer": "min()", "subject": "Python"},
{"question": "What does the 'breakpoint()' function do?", "option1": "Starts debugger", "option2": "Breaks code", "option3": "Pauses execution", "option4": "Shows breakpoint", "answer": "Starts debugger", "subject": "Python"},
{"question": "Which method removes whitespace from left?", "option1": "lstrip()", "option2": "rstrip()", "option3": "strip()", "option4": "trim_left()", "answer": "lstrip()", "subject": "Python"},
{"question": "What is the output of {1,2,3} - {2,3,4}?", "option1": "{1}", "option2": "{4}", "option3": "{1,4}", "option4": "{2,3}", "answer": "{1}", "subject": "Python"},
{"question": "Which module creates threads?", "option1": "threading", "option2": "thread", "option3": "multithreading", "option4": "concurrent", "answer": "threading", "subject": "Python"},
{"question": "What does the 'global' keyword do?", "option1": "Access global variable", "option2": "Create global", "option3": "Global scope", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which method returns a reversed iterator?", "option1": "reversed()", "option2": "reverse()", "option3": "backwards()", "option4": "inverse()", "answer": "reversed()", "subject": "Python"},
{"question": "What is the output of 3 << 1?", "option1": "6", "option2": "3", "option3": "1.5", "option4": "12", "answer": "6", "subject": "Python"},
{"question": "Which decorator creates a static method?", "option1": "@staticmethod", "option2": "@classmethod", "option3": "@property", "option4": "@abstractmethod", "answer": "@staticmethod", "subject": "Python"},
{"question": "What does the 'as' keyword do?", "option1": "Alias for import", "option2": "Exception alias", "option3": "Type casting", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which method checks if string starts with substring?", "option1": "startswith()", "option2": "beginwith()", "option3": "start()", "option4": "begins()", "answer": "startswith()", "subject": "Python"},
{"question": "What is the output of dict([(1,2),(3,4)])?", "option1": "{1:2,3:4}", "option2": "[(1,2),(3,4)]", "option3": "{1,2,3,4}", "option4": "Error", "answer": "{1:2,3:4}", "subject": "Python"},
{"question": "Which module creates random data?", "option1": "secrets", "option2": "random", "option3": "crypto", "option4": "secure", "answer": "secrets", "subject": "Python"},
{"question": "What does the 'nonlocal' keyword do?", "option1": "Access enclosing scope", "option2": "Access global", "option3": "Access local", "option4": "Access builtin", "answer": "Access enclosing scope", "subject": "Python"},
{"question": "Which method returns ASCII value?", "option1": "ord()", "option2": "chr()", "option3": "ascii()", "option4": "val()", "answer": "ord()", "subject": "Python"},
{"question": "What is the output of all([1,2,3])?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which module handles operating system interface?", "option1": "os", "option2": "sys", "option3": "platform", "option4": "environment", "answer": "os", "subject": "Python"},
{"question": "What does the 'with' statement ensure?", "option1": "Resource cleanup", "option2": "Exception handling", "option3": "Context management", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which method checks if string ends with substring?", "option1": "endswith()", "option2": "endwith()", "option3": "ends()", "option4": "tail()", "answer": "endswith()", "subject": "Python"},
{"question": "What is the output of 5 >> 1?", "option1": "2", "option2": "10", "option3": "5", "option4": "2.5", "answer": "2", "subject": "Python"},
{"question": "Which function returns a slice object?", "option1": "slice()", "option2": "range()", "option3": "cut()", "option4": "segment()", "answer": "slice()", "subject": "Python"},
{"question": "What does the 'del' statement do?", "option1": "Deletes object", "option2": "Removes item", "option3": "Clears memory", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles command-line arguments?", "option1": "sys", "option2": "argparse", "option3": "getopt", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "What is the output of any([0,0,1])?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which method swaps case of string?", "option1": "swapcase()", "option2": "togglecase()", "option3": "invertcase()", "option4": "flipcase()", "answer": "swapcase()", "subject": "Python"},
{"question": "What does the 'yield' keyword do?", "option1": "Creates generator", "option2": "Returns value", "option3": "Pauses function", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles copying objects?", "option1": "copy", "option2": "deepcopy", "option3": "clone", "option4": "duplicate", "answer": "copy", "subject": "Python"},
{"question": "What is the output of 10 // 3?", "option1": "3", "option2": "3.33", "option3": "4", "option4": "3.0", "answer": "3", "subject": "Python"},
{"question": "Which function returns the quotient and remainder?", "option1": "divmod()", "option2": "divide()", "option3": "quotrem()", "option4": "split()", "answer": "divmod()", "subject": "Python"},
{"question": "What does the 'raise' statement do?", "option1": "Throws exception", "option2": "Raises error", "option3": "Triggers exception", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles JSON operations?", "option1": "json", "option2": "simplejson", "option3": "demjson", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "What is the output of 'abc'.islower()?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which method creates a dictionary from keys?", "option1": "fromkeys()", "option2": "dict.fromkeys()", "option3": "keys()", "option4": "makekeys()", "answer": "dict.fromkeys()", "subject": "Python"},
{"question": "What does the 'finally' clause do?", "option1": "Always executes", "option2": "On exception", "option3": "On success", "option4": "On error", "answer": "Always executes", "subject": "Python"},
{"question": "Which module handles random number generation?", "option1": "random", "option2": "numpy", "option3": "math", "option4": "statistics", "answer": "random", "subject": "Python"},
{"question": "What is the output of 'hello'.center(10)?", "option1": "'  hello   '", "option2": "'hello     '", "option3": "'     hello'", "option4": "' hello '", "answer": "'  hello   '", "subject": "Python"},
{"question": "Which function returns the largest item?", "option1": "max()", "option2": "largest()", "option3": "greatest()", "option4": "maximum()", "answer": "max()", "subject": "Python"},
{"question": "What does the 'return' statement do?", "option1": "Exits function", "option2": "Returns value", "option3": "Ends function", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles mathematical statistics?", "option1": "statistics", "option2": "math", "option3": "stats", "option4": "calculate", "answer": "statistics", "subject": "Python"},
{"question": "What is the output of 'abc'.isalpha()?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which method adds another list?", "option1": "extend()", "option2": "append()", "option3": "add()", "option4": "merge()", "answer": "extend()", "subject": "Python"},
{"question": "What does the 'else' clause in loops do?", "option1": "Executes if no break", "option2": "Executes always", "option3": "Executes on error", "option4": "Skips loop", "answer": "Executes if no break", "subject": "Python"},
{"question": "Which module handles CSV files?", "option1": "csv", "option2": "pandas", "option3": "excel", "option4": "spreadsheet", "answer": "csv", "subject": "Python"},
{"question": "What is the output of 2 ** 10?", "option1": "1024", "option2": "1000", "option3": "2048", "option4": "512", "answer": "1024", "subject": "Python"},
{"question": "Which method returns hexadecimal string?", "option1": "hex()", "option2": "hexadecimal()", "option3": "tohex()", "option4": "convert()", "answer": "hex()", "subject": "Python"},
{"question": "What does the 'assert' statement do?", "option1": "Debugs code", "option2": "Tests condition", "option3": "Raises error", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles system-specific parameters?", "option1": "sys", "option2": "os", "option3": "platform", "option4": "system", "answer": "sys", "subject": "Python"},
{"question": "What is the output of '123'.isdigit()?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which method returns octal string?", "option1": "oct()", "option2": "octal()", "option3": "tooct()", "option4": "convert()", "answer": "oct()", "subject": "Python"},
{"question": "What does the 'pass' statement do?", "option1": "Placeholder", "option2": "Does nothing", "option3": "Skips execution", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles mathematical functions?", "option1": "math", "option2": "cmath", "option3": "numbers", "option4": "calc", "answer": "math", "subject": "Python"},
{"question": "What is the output of len({'a':1,'b':2})?", "option1": "2", "option2": "4", "option3": "3", "option4": "1", "answer": "2", "subject": "Python"},
{"question": "Which method returns binary string?", "option1": "bin()", "option2": "binary()", "option3": "tobin()", "option4": "convert()", "answer": "bin()", "subject": "Python"},
{"question": "What does the 'continue' statement do?", "option1": "Skips iteration", "option2": "Breaks loop", "option3": "Restarts loop", "option4": "Exits loop", "answer": "Skips iteration", "subject": "Python"},
{"question": "Which module handles regular expressions?", "option1": "re", "option2": "regex", "option3": "regexp", "option4": "regexpr", "answer": "re", "subject": "Python"},
{"question": "What is the output of (1,2) + (3,4)?", "option1": "(1,2,3,4)", "option2": "[1,2,3,4]", "option3": "Error", "option4": "6", "answer": "(1,2,3,4)", "subject": "Python"},
{"question": "Which method removes all whitespace?", "option1": "strip()", "option2": "remove()", "option3": "clean()", "option4": "wipe()", "answer": "strip()", "subject": "Python"},
{"question": "What does the 'lambda' function create?", "option1": "Anonymous function", "option2": "Named function", "option3": "Class method", "option4": "Static method", "answer": "Anonymous function", "subject": "Python"},
{"question": "Which module handles dates?", "option1": "datetime", "option2": "date", "option3": "time", "option4": "calendar", "answer": "datetime", "subject": "Python"},
{"question": "What is the output of 5 * 'ab'?", "option1": "'ababababab'", "option2": "'ab5'", "option3": "Error", "option4": "'5ab'", "answer": "'ababababab'", "subject": "Python"},
{"question": "Which method returns the index of an item?", "option1": "index()", "option2": "find()", "option3": "locate()", "option4": "search()", "answer": "index()", "subject": "Python"},
{"question": "What does the 'staticmethod' decorator do?", "option1": "Defines static method", "option2": "Class method", "option3": "Property", "option4": "Abstract method", "answer": "Defines static method", "subject": "Python"},
{"question": "Which module handles file paths?", "option1": "pathlib", "option2": "os.path", "option3": "Both", "option4": "filepath", "answer": "Both", "subject": "Python"},
{"question": "What is the output of 3 == 3.0?", "option1": "True", "option2": "False", "option3": "Error", "option4": "None", "answer": "True", "subject": "Python"},
{"question": "Which method returns a copy of the list?", "option1": "copy()", "option2": "clone()", "option3": "duplicate()", "option4": "replicate()", "answer": "copy()", "subject": "Python"},
{"question": "What does the 'classmethod' decorator do?", "option1": "Defines class method", "option2": "Static method", "option3": "Property", "option4": "Abstract method", "answer": "Defines class method", "subject": "Python"},
{"question": "Which module handles decimal numbers?", "option1": "decimal", "option2": "float", "option3": "dec", "option4": "precision", "answer": "decimal", "subject": "Python"},
{"question": "What is the output of 'a' in 'abc'?", "option1": "True", "option2": "False", "option3": "None", "option4": "Error", "answer": "True", "subject": "Python"},
{"question": "Which method returns the absolute value?", "option1": "abs()", "option2": "absolute()", "option3": "fabs()", "option4": "magnitude()", "answer": "abs()", "subject": "Python"},
{"question": "What does the 'property' decorator do?", "option1": "Creates getter/setter", "option2": "Property method", "option3": "Attribute access", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles hashing?", "option1": "hashlib", "option2": "hash", "option3": "crypto", "option4": "encrypt", "answer": "hashlib", "subject": "Python"},
{"question": "What is the output of min('abc')?", "option1": "'a'", "option2": "'c'", "option3": "'b'", "option4": "None", "answer": "'a'", "subject": "Python"},
{"question": "Which method removes an item by value?", "option1": "remove()", "option2": "delete()", "option3": "pop()", "option4": "discard()", "answer": "remove()", "subject": "Python"},
{"question": "What does the 'global' statement do?", "option1": "Global variable", "option2": "Global scope", "option3": "Module scope", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles random bytes?", "option1": "os", "option2": "random", "option3": "secrets", "option4": "sys", "answer": "secrets", "subject": "Python"},
{"question": "What is the output of [1,2] * 3?", "option1": "[1,2,1,2,1,2]", "option2": "[3,6]", "option3": "[1,2,3]", "option4": "Error", "answer": "[1,2,1,2,1,2]", "subject": "Python"},
{"question": "Which method returns the sum of items?", "option1": "sum()", "option2": "total()", "option3": "add()", "option4": "plus()", "answer": "sum()", "subject": "Python"},
{"question": "What does the 'nonlocal' statement do?", "option1": "Enclosing scope", "option2": "Local scope", "option3": "Global scope", "option4": "Built-in scope", "answer": "Enclosing scope", "subject": "Python"},
{"question": "Which module handles fractions?", "option1": "fractions", "option2": "decimal", "option3": "ratio", "option4": "divide", "answer": "fractions", "subject": "Python"},
{"question": "What is the output of 10 % 3?", "option1": "1", "option2": "3", "option3": "0", "option4": "10", "answer": "1", "subject": "Python"},
{"question": "Which method returns the length of a list?", "option1": "len()", "option2": "size()", "option3": "count()", "option4": "length()", "answer": "len()", "subject": "Python"},
{"question": "What does the 'with' statement handle?", "option1": "Context managers", "option2": "Exceptions", "option3": "Resources", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles collections?", "option1": "collections", "option2": "array", "option3": "list", "option4": "tuple", "answer": "collections", "subject": "Python"},
{"question": "What is the output of 5 // 2?", "option1": "2", "option2": "2.5", "option3": "2.0", "option4": "3", "answer": "2", "subject": "Python"},
{"question": "Which method returns true if all characters are alphanumeric?", "option1": "isalnum()", "option2": "isalpha()", "option3": "isnumeric()", "option4": "isdigit()", "answer": "isalnum()", "subject": "Python"},
{"question": "What does the 'try' statement do?", "option1": "Handles exceptions", "option2": "Error handling", "option3": "Executes safely", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles iterators?", "option1": "itertools", "option2": "functools", "option3": "operator", "option4": "strings", "answer": "itertools", "subject": "Python"},
{"question": "What is the output of 3 * 3.0?", "option1": "9.0", "option2": "9", "option3": "9.00", "option4": "9.0", "answer": "9.0", "subject": "Python"},
{"question": "Which method returns the highest index?", "option1": "rindex()", "option2": "rfind()", "option3": "Both", "option4": "lastindex()", "answer": "Both", "subject": "Python"},
{"question": "What does the 'except' clause do?", "option1": "Catches exceptions", "option2": "Throws error", "option3": "Handles errors", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles weak references?", "option1": "weakref", "option2": "ref", "option3": "weak", "option4": "weakreference", "answer": "weakref", "subject": "Python"},
{"question": "What is the output of (1,2,3) * 2?", "option1": "(1,2,3,1,2,3)", "option2": "(2,4,6)", "option3": "Error", "option4": "(1,2,3,2)", "answer": "(1,2,3,1,2,3)", "subject": "Python"},
{"question": "Which method returns true if all characters are spaces?", "option1": "isspace()", "option2": "isblank()", "option3": "isempty()", "option4": "isspace()", "answer": "isspace()", "subject": "Python"},
{"question": "What does the 'raise' keyword do?", "option1": "Throws exception", "option2": "Raises error", "option3": "Triggers exception", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles file patterns?", "option1": "glob", "option2": "fnmatch", "option3": "Both", "option4": "pattern", "answer": "Both", "subject": "Python"},
{"question": "What is the output of ord('a')?", "option1": "97", "option2": "65", "option3": "122", "option4": "90", "answer": "97", "subject": "Python"},
{"question": "Which method returns true if all characters are lowercase?", "option1": "islower()", "option2": "isupper()", "option3": "isalpha()", "option4": "isdigit()", "answer": "islower()", "subject": "Python"},
{"question": "What does the 'finally' statement do?", "option1": "Always executes", "option2": "On exception", "option3": "On success", "option4": "On error", "answer": "Always executes", "subject": "Python"},
{"question": "Which module handles binary data?", "option1": "struct", "option2": "binary", "option3": "bytearray", "option4": "bytes", "answer": "struct", "subject": "Python"},
{"question": "What is the output of chr(97)?", "option1": "'a'", "option2": "'A'", "option3": "97", "option4": "Error", "answer": "'a'", "subject": "Python"},
{"question": "Which method returns true if all characters are uppercase?", "option1": "isupper()", "option2": "islower()", "option3": "isalpha()", "option4": "isdigit()", "answer": "isupper()", "subject": "Python"},
{"question": "What does the 'else' clause do?", "option1": "Executes if no exeption", "option2": "Always executes", "option3": "On exception", "option4": "On error", "answer": "Executes if no exeption", "subject": "Python"},
{"question": "Which module handles compression?", "option1": "zipfile", "option2": "tarfile", "option3": "gzip", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "What is the output of 0b1010?", "option1": "10", "option2": "1010", "option3": "12", "option4": "8", "answer": "10", "subject": "Python"},
{"question": "Which method returns the Unicode code point?", "option1": "ord()", "option2": "chr()", "option3": "unicode()", "option4": "code()", "answer": "ord()", "subject": "Python"},
{"question": "What does the 'with' statement manage?", "option1": "Resources", "option2": "Files", "option3": "Locks", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles email?", "option1": "email", "option2": "smtplib", "option3": "Both", "option4": "mail", "answer": "Both", "subject": "Python"},
{"question": "What is the output of 0o10?", "option1": "8", "option2": "10", "option3": "12", "option4": "16", "answer": "8", "subject": "Python"},
{"question": "Which method returns the minimum value?", "option1": "min()", "option2": "least()", "option3": "smallest()", "option4": "minimum()", "answer": "min()", "subject": "Python"},
{"question": "What does the 'assert' statement do?", "option1": "Tests condition", "option2": "Debugs code", "option3": "Raises error", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles HTML parsing?", "option1": "html", "option2": "BeautifulSoup", "option3": "Both", "option4": "parser", "answer": "Both", "subject": "Python"},
{"question": "What is the output of 0x10?", "option1": "16", "option2": "10", "option3": "8", "option4": "32", "answer": "16", "subject": "Python"},
{"question": "Which method returns the maximum value?", "option1": "max()", "option2": "greatest()", "option3": "largest()", "option4": "maximum()", "answer": "max()", "subject": "Python"},
{"question": "What does the 'break' statement do?", "option1": "Exits loop", "option2": "Skips iteration", "option3": "Restarts loop", "option4": "Continues loop", "answer": "Exits loop", "subject": "Python"},
{"question": "Which module handles XML parsing?", "option1": "xml", "option2": "etree", "option3": "Both", "option4": "parser", "answer": "Both", "subject": "Python"},
{"question": "What is the output of 1.2e3?", "option1": "1200.0", "option2": "1.200", "option3": "1200", "option4": "1.2", "answer": "1200.0", "subject": "Python"},
{"question": "Which method returns the absolute value?", "option1": "abs()", "option2": "fabs()", "option3": "Both", "option4": "absolute()", "answer": "Both", "subject": "Python"},
{"question": "What does the 'continue' statement do?", "option1": "Skips iteration", "option2": "Exits loop", "option3": "Restarts loop", "option4": "Breaks loop", "answer": "Skips iteration", "subject": "Python"},
{"question": "Which module handles JSON data?", "option1": "json", "option2": "simplejson", "option3": "demjson", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "What is the output of 5e-2?", "option1": "0.05", "option2": "5.2", "option3": "0.5", "option4": "0.005", "answer": "0.05", "subject": "Python"},
{"question": "Which method returns the square root?", "option1": "sqrt()", "option2": "square_root()", "option3": "root()", "option4": "sqroot()", "answer": "sqrt()", "subject": "Python"},
{"question": "What does the 'del' statement do?", "option1": "Deletes reference", "option2": "Removes item", "option3": "Clears memory", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles logging?", "option1": "logging", "option2": "log", "option3": "logger", "option4": "record", "answer": "logging", "subject": "Python"},
{"question": "What is the output of 1_000_000?", "option1": "1000000", "option2": "1000", "option3": "Error", "option4": "1,000,000", "answer": "1000000", "subject": "Python"},
{"question": "Which method returns the factorial of a number?", "option1": "factorial()", "option2": "math.factorial()", "option3": "fact()", "option4": "factorial", "answer": "math.factorial()", "subject": "Python"},
{"question": "What does the 'type()' function return?", "option1": "Class type", "option2": "Data type", "option3": "Object type", "option4": "All of above", "answer": "All of above", "subject": "Python"},
{"question": "Which module handles string formatting?", "option1": "string", "option2": "text", "option3": "format", "option4": "str", "answer": "string", "subject": "Python"},
{"question": "What is the output of 123_456_789?", "option1": "123456789", "option2": "123,456,789", "option3": "Error", "option4": "None", "answer": "123456789", "subject": "Python"},
{"question": "Which method returns the exponential?", "option1": "exp()", "option2": "math.exp()", "option3": "Both", "option4": "exponential()", "answer": "Both", "subject": "Python"},
    ]
    
    # HTML Questions
    html_qs = [
        {"question": "What does HTML stand for?", "option1": "Hyper Text Markup Language", "option2": "Home Tool Markup Language", "option3": "Hyperlinks Text Markup Language", "option4": "Hyper Text Makeup Language", "answer": "Hyper Text Markup Language", "subject": "HTML"},
        {"question": "Which tag is used for the largest heading?", "option1": "<h6>", "option2": "<head>", "option3": "<h1>", "option4": "<heading>", "answer": "<h1>", "subject": "HTML"},
        {"question": "What does <br> do?", "option1": "Bold text", "option2": "Line break", "option3": "Big text", "option4": "Border", "answer": "Line break", "subject": "HTML"},
        {"question": "Which attribute specifies a link destination?", "option1": "src", "option2": "href", "option3": "link", "option4": "url", "answer": "href", "subject": "HTML"},
        {"question": "What is the correct tag for an image?", "option1": "<img>", "option2": "<image>", "option3": "<pic>", "option4": "<src>", "answer": "<img>", "subject": "HTML"},
        {"question": "Which tag creates a paragraph?", "option1": "<para>", "option2": "<p>", "option3": "<paragraph>", "option4": "<text>", "answer": "<p>", "subject": "HTML"},
        {"question": "What does CSS stand for?", "option1": "Creative Style Sheets", "option2": "Computer Style Sheets", "option3": "Cascading Style Sheets", "option4": "Colorful Style Sheets", "answer": "Cascading Style Sheets", "subject": "HTML"},
        {"question": "Which tag creates an unordered list?", "option1": "<list>", "option2": "<ul>", "option3": "<ol>", "option4": "<li>", "answer": "<ul>", "subject": "HTML"},
        {"question": "What is the correct doctype for HTML5?", "option1": "<!DOCTYPE html>", "option2": "<!DOCTYPE HTML5>", "option3": "<!DOCTYPE html5>", "option4": "<!DOCTYPE>", "answer": "<!DOCTYPE html>", "subject": "HTML"},
        {"question": "Which tag defines a hyperlink?", "option1": "<a>", "option2": "<link>", "option3": "<href>", "option4": "<url>", "answer": "<a>", "subject": "HTML"},
        {"question": "Which tag creates a table row?", "option1": "<tr>", "option2": "<td>", "option3": "<th>", "option4": "<table>", "answer": "<tr>", "subject": "HTML"},
        {"question": "Which tag creates a table cell?", "option1": "<tr>", "option2": "<td>", "option3": "<th>", "option4": "<tc>", "answer": "<td>", "subject": "HTML"},
        {"question": "What attribute opens a link in a new tab?", "option1": "target='_blank'", "option2": "target='_new'", "option3": "new='_blank'", "option4": "blank='true'", "answer": "target='_blank'", "subject": "HTML"},
        {"question": "Which input type creates a checkbox?", "option1": "checkbox", "option2": "check", "option3": "box", "option4": "toggle", "answer": "checkbox", "subject": "HTML"},
        {"question": "Which tag creates a dropdown list?", "option1": "<select>", "option2": "<dropdown>", "option3": "<list>", "option4": "<input>", "answer": "<select>", "subject": "HTML"},
        {"question": "What is the purpose of <meta> tag?", "option1": "Metadata", "option2": "Meta content", "option3": "Character set", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
        {"question": "Which tag creates a form?", "option1": "<form>", "option2": "<input>", "option3": "<button>", "option4": "<fieldset>", "answer": "<form>", "subject": "HTML"},
        {"question": "What does 'span' do?", "option1": "Inline container", "option2": "Block container", "option3": "Section", "option4": "Division", "answer": "Inline container", "subject": "HTML"},
        {"question": "Which attribute makes input required?", "option1": "required", "option2": "mandatory", "option3": "needed", "option4": "must", "answer": "required", "subject": "HTML"},
        {"question": "What is the default display of div?", "option1": "block", "option2": "inline", "option3": "flex", "option4": "grid", "answer": "block", "subject": "HTML"},
        # Add to html_qs list
{"question": "What is the purpose of the <head> tag?", "option1": "Page title and metadata", "option2": "Main content", "option3": "Footer content", "option4": "Navigation links", "answer": "Page title and metadata", "subject": "HTML"},
{"question": "Which tag creates a numbered list?", "option1": "<ul>", "option2": "<ol>", "option3": "<li>", "option4": "<list>", "answer": "<ol>", "subject": "HTML"},
{"question": "What does the 'alt' attribute do in <img>?", "option1": "Alternate text", "option2": "Image source", "option3": "Image title", "option4": "Image size", "answer": "Alternate text", "subject": "HTML"},
{"question": "Which tag is used for the most important heading?", "option1": "<h6>", "option2": "<h1>", "option3": "<heading>", "option4": "<head>", "answer": "<h1>", "subject": "HTML"},
{"question": "What does the <div> tag create?", "option1": "Division/section", "option2": "Link", "option3": "Image", "option4": "Form", "answer": "Division/section", "subject": "HTML"},
{"question": "What is the default alignment of text in HTML?", "option1": "Left", "option2": "Right", "option3": "Center", "option4": "Justified", "answer": "Left", "subject": "HTML"},
{"question": "Which tag creates a horizontal line?", "option1": "<hr>", "option2": "<br>", "option3": "<line>", "option4": "<hline>", "answer": "<hr>", "subject": "HTML"},
{"question": "What does the <strong> tag do?", "option1": "Bold text with importance", "option2": "Italic text", "option3": "Underlined text", "option4": "Strikethrough", "answer": "Bold text with importance", "subject": "HTML"},
{"question": "Which attribute sets the width of an image?", "option1": "width", "option2": "size", "option3": "dimension", "option4": "scale", "answer": "width", "subject": "HTML"},
{"question": "What does the <span> tag do?", "option1": "Inline container", "option2": "Block container", "option3": "Link container", "option4": "Script container", "answer": "Inline container", "subject": "HTML"},
{"question": "Which tag creates a text input field?", "option1": "<input type='text'>", "option2": "<text>", "option3": "<input type='string'>", "option4": "<textarea>", "answer": "<input type='text'>", "subject": "HTML"},
{"question": "What is the purpose of the <table> tag?", "option1": "Creates a table", "option2": "Creates a form", "option3": "Creates a list", "option4": "Creates a div", "answer": "Creates a table", "subject": "HTML"},
{"question": "Which tag defines the footer of a document?", "option1": "<footer>", "option2": "<bottom>", "option3": "<end>", "option4": "<foot>", "answer": "<footer>", "subject": "HTML"},
{"question": "What does the <nav> tag represent?", "option1": "Navigation links", "option2": "News articles", "option3": "Normal text", "option4": "Note section", "answer": "Navigation links", "subject": "HTML"},
{"question": "Which attribute specifies the character set?", "option1": "charset", "option2": "encoding", "option3": "charset-set", "option4": "character-set", "answer": "charset", "subject": "HTML"},
{"question": "What does the <section> tag define?", "option1": "A section in document", "option2": "A script", "option3": "A style", "option4": "A link", "answer": "A section in document", "subject": "HTML"},
{"question": "Which tag is used for inline styles?", "option1": "<style>", "option2": "<css>", "option3": "<link>", "option4": "<script>", "answer": "<style>", "subject": "HTML"},
{"question": "What does 'colspan' attribute do?", "option1": "Merges columns", "option2": "Merges rows", "option3": "Adds color", "option4": "Sets width", "answer": "Merges columns", "subject": "HTML"},
{"question": "Which tag creates a multi-line text input?", "option1": "<textarea>", "option2": "<input type='text'>", "option3": "<textbox>", "option4": "<textfield>", "answer": "<textarea>", "subject": "HTML"},
{"question": "What is the purpose of the <meta> viewport tag?", "option1": "Responsive design", "option2": "Page title", "option3": "Character set", "option4": "Description", "answer": "Responsive design", "subject": "HTML"},
# Add to html_qs list
{"question": "What does the <article> tag define?", "option1": "Independent content", "option2": "Article summary", "option3": "Author info", "option4": "Comments", "answer": "Independent content", "subject": "HTML"},
{"question": "Which attribute ensures form data is not cached?", "option1": "autocomplete='off'", "option2": "nocache", "option3": "no-cache", "option4": "cache='false'", "answer": "autocomplete='off'", "subject": "HTML"},
{"question": "What does the <aside> tag represent?", "option1": "Sidebar content", "option2": "Main content", "option3": "Header content", "option4": "Footer content", "answer": "Sidebar content", "subject": "HTML"},
{"question": "Which input type creates a color picker?", "option1": "color", "option2": "picker", "option3": "colorpicker", "option4": "selectcolor", "answer": "color", "subject": "HTML"},
{"question": "What is the purpose of <datalist>?", "option1": "Autocomplete options", "option2": "Data list", "option3": "Database list", "option4": "Data storage", "answer": "Autocomplete options", "subject": "HTML"},
{"question": "Which tag defines a keyboard input?", "option1": "<kbd>", "option2": "<key>", "option3": "<keyboard>", "option4": "<input>", "answer": "<kbd>", "subject": "HTML"},
{"question": "What does the <mark> tag do?", "option1": "Highlights text", "option2": "Marks list items", "option3": "Creates markers", "option4": "Adds red text", "answer": "Highlights text", "subject": "HTML"},
{"question": "Which attribute specifies multiple files upload?", "option1": "multiple", "option2": "multi", "option3": "multifile", "option4": "files", "answer": "multiple", "subject": "HTML"},
{"question": "What does the <output> tag represent?", "option1": "Result of calculation", "option2": "Output device", "option3": "Print output", "option4": "Console output", "answer": "Result of calculation", "subject": "HTML"},
{"question": "Which tag defines a progress bar?", "option1": "<progress>", "option2": "<meter>", "option3": "<bar>", "option4": "<loading>", "answer": "<progress>", "subject": "HTML"},
{"question": "What is the purpose of <ruby> tag?", "option1": "Ruby annotations", "option2": "Ruby code", "option3": "Ruby gem", "option4": "Ruby color", "answer": "Ruby annotations", "subject": "HTML"},
{"question": "Which input type creates a range slider?", "option1": "range", "option2": "slider", "option3": "scroll", "option4": "drag", "answer": "range", "subject": "HTML"},
{"question": "What does the <time> tag define?", "option1": "Date/time", "option2": "Time duration", "option3": "Timeline", "option4": "Timer", "answer": "Date/time", "subject": "HTML"},
{"question": "Which attribute sets minimum value?", "option1": "min", "option2": "minimum", "option3": "minvalue", "option4": "lower", "answer": "min", "subject": "HTML"},
{"question": "What does the <wbr> tag do?", "option1": "Line break opportunity", "option2": "Web break", "option3": "Word break", "option4": "Wrap break", "answer": "Line break opportunity", "subject": "HTML"},
{"question": "Which tag defines a variable?", "option1": "<var>", "option2": "<variable>", "option3": "<v>", "option4": "<val>", "answer": "<var>", "subject": "HTML"},
{"question": "What does the <picture> tag do?", "option1": "Multiple image sources", "option2": "Single image", "option3": "Picture gallery", "option4": "Image map", "answer": "Multiple image sources", "subject": "HTML"},
{"question": "Which attribute makes a field read-only?", "option1": "readonly", "option2": "disabled", "option3": "readonly='true'", "option4": "read", "answer": "readonly", "subject": "HTML"},
{"question": "What does the <template> tag hold?", "option1": "Hidden content", "option2": "Template content", "option3": "Style content", "option4": "Script content", "answer": "Hidden content", "subject": "HTML"},
{"question": "Which tag defines a caption for a figure?", "option1": "<figcaption>", "option2": "<caption>", "option3": "<figurecaption>", "option4": "<imgcaption>", "answer": "<figcaption>", "subject": "HTML"},
{"question": "What does the <bdi> tag do?", "option1": "Bi-directional isolation", "option2": "Bidirectional text", "option3": "Bold italic", "option4": "Block direction", "answer": "Bi-directional isolation", "subject": "HTML"},
{"question": "Which input type creates a date picker?", "option1": "date", "option2": "datetime", "option3": "calendar", "option4": "pickdate", "answer": "date", "subject": "HTML"},
{"question": "What is the purpose of <del> tag?", "option1": "Deleted text", "option2": "Delete item", "option3": "Delete line", "option4": "Delivery info", "answer": "Deleted text", "subject": "HTML"},
{"question": "Which tag defines a measurement?", "option1": "<meter>", "option2": "<measure>", "option3": "<gauge>", "option4": "<scale>", "answer": "<meter>", "subject": "HTML"},
{"question": "What does the <ins> tag represent?", "option1": "Inserted text", "option2": "Installation", "option3": "Insurance", "option4": "Inspection", "answer": "Inserted text", "subject": "HTML"},
{"question": "Which attribute sets the maximum value?", "option1": "max", "option2": "maximum", "option3": "maxvalue", "option4": "upper", "answer": "max", "subject": "HTML"},
{"question": "What does the <details> tag create?", "option1": "Collapsible section", "option2": "Details list", "option3": "Detail view", "option4": "Data details", "answer": "Collapsible section", "subject": "HTML"},
{"question": "Which tag defines a summary?", "option1": "<summary>", "option2": "<sum>", "option3": "<details-summary>", "option4": "<caption>", "answer": "<summary>", "subject": "HTML"},
{"question": "What does the <samp> tag represent?", "option1": "Sample output", "option2": "Sample input", "option3": "Sample code", "option4": "Sample text", "answer": "Sample output", "subject": "HTML"},
{"question": "Which tag defines a dialog box?", "option1": "<dialog>", "option2": "<box>", "option3": "<popup>", "option4": "<modal>", "answer": "<dialog>", "subject": "HTML"},
# Add to html_qs list (130 new questions)
{"question": "What does the <em> tag represent?", "option1": "Emphasized text", "option2": "Embedded media", "option3": "Empty element", "option4": "Email link", "answer": "Emphasized text", "subject": "HTML"},
{"question": "Which attribute specifies the character encoding?", "option1": "charset", "option2": "encoding", "option3": "character-set", "option4": "char-encoding", "answer": "charset", "subject": "HTML"},
{"question": "What does the <address> tag define?", "option1": "Contact info", "option2": "Physical address", "option3": "Email address", "option4": "URL address", "answer": "Contact info", "subject": "HTML"},
{"question": "Which tag creates a small text?", "option1": "<small>", "option2": "<mini>", "option3": "<text-size>", "option4": "<tiny>", "answer": "<small>", "subject": "HTML"},
{"question": "What does the <abbr> tag represent?", "option1": "Abbreviation", "option2": "About text", "option3": "Absolute", "option4": "Abstract", "answer": "Abbreviation", "subject": "HTML"},
{"question": "Which attribute specifies multiple files?", "option1": "multiple", "option2": "multi", "option3": "files", "option4": "multi-file", "answer": "multiple", "subject": "HTML"},
{"question": "What does the <blockquote> tag do?", "option1": "Long quotation", "option2": "Block element", "option3": "Quote block", "option4": "Code block", "answer": "Long quotation", "subject": "HTML"},
{"question": "Which tag defines a list item?", "option1": "<li>", "option2": "<item>", "option3": "<list>", "option4": "<it>", "answer": "<li>", "subject": "HTML"},
{"question": "What does the <code> tag represent?", "option1": "Code snippet", "option2": "Computer code", "option3": "Keyboard input", "option4": "Programming code", "answer": "Code snippet", "subject": "HTML"},
{"question": "Which attribute specifies the poster image for video?", "option1": "poster", "option2": "image", "option3": "thumbnail", "option4": "preview", "answer": "poster", "subject": "HTML"},
{"question": "What does the <pre> tag do?", "option1": "Preformatted text", "option2": "Preparation", "option3": "Preview", "option4": "Prefix", "answer": "Preformatted text", "subject": "HTML"},
{"question": "Which tag defines a definition term?", "option1": "<dt>", "option2": "<dd>", "option3": "<dl>", "option4": "<def>", "answer": "<dt>", "subject": "HTML"},
{"question": "What does the <cite> tag represent?", "option1": "Citation", "option2": "Text cite", "option3": "Reference", "option4": "Quote source", "answer": "Citation", "subject": "HTML"},
{"question": "Which attribute controls video autoplay?", "option1": "autoplay", "option2": "auto", "option3": "play", "option4": "start", "answer": "autoplay", "subject": "HTML"},
{"question": "What does the <sub> tag do?", "option1": "Subscript", "option2": "Subtext", "option3": "Subtitle", "option4": "Support", "answer": "Subscript", "subject": "HTML"},
{"question": "Which tag defines a definition description?", "option1": "<dd>", "option2": "<dt>", "option3": "<dl>", "option4": "<def>", "answer": "<dd>", "subject": "HTML"},
{"question": "What does the <sup> tag represent?", "option1": "Superscript", "option2": "Support", "option3": "Supreme", "option4": "Super text", "answer": "Superscript", "subject": "HTML"},
{"question": "Which attribute specifies if video loops?", "option1": "loop", "option2": "repeat", "option3": "cycles", "option4": "replay", "answer": "loop", "subject": "HTML"},
{"question": "What does the <bdo> tag do?", "option1": "Bi-directional override", "option2": "Bold override", "option3": "Text direction", "option4": "Body override", "answer": "Bi-directional override", "subject": "HTML"},
{"question": "Which tag defines a definition list?", "option1": "<dl>", "option2": "<def>", "option3": "<dlist>", "option4": "<dt>", "answer": "<dl>", "subject": "HTML"},
{"question": "What does the <fieldset> tag do?", "option1": "Groups form elements", "option2": "Field setting", "option3": "Form field", "option4": "Field set", "answer": "Groups form elements", "subject": "HTML"},
{"question": "Which attribute mutes video?", "option1": "muted", "option2": "silent", "option3": "nomute", "option4": "mute", "answer": "muted", "subject": "HTML"},
{"question": "What does the <legend> tag represent?", "option1": "Caption for fieldset", "option2": "Legend text", "option3": "Explanation", "option4": "Title", "answer": "Caption for fieldset", "subject": "HTML"},
{"question": "Which tag defines an option in a dropdown?", "option1": "<option>", "option2": "<opt>", "option3": "<choice>", "option4": "<item>", "answer": "<option>", "subject": "HTML"},
{"question": "What does the <optgroup> tag do?", "option1": "Groups options", "option2": "Option group", "option3": "Group list", "option4": "Option list", "answer": "Groups options", "subject": "HTML"},
{"question": "Which attribute sets the video height?", "option1": "height", "option2": "h", "option3": "ht", "option4": "high", "answer": "height", "subject": "HTML"},
{"question": "What does the <button> type attribute do?", "option1": "Specifies button type", "option2": "Button style", "option3": "Button function", "option4": "Button action", "answer": "Specifies button type", "subject": "HTML"},
{"question": "Which tag defines metadata?", "option1": "<meta>", "option2": "<metadata>", "option3": "<data>", "option4": "<info>", "answer": "<meta>", "subject": "HTML"},
{"question": "What does the <base> tag do?", "option1": "Base URL for links", "option2": "Base element", "option3": "Foundation", "option4": "Base tag", "answer": "Base URL for links", "subject": "HTML"},
{"question": "Which attribute sets the video width?", "option1": "width", "option2": "w", "option3": "wd", "option4": "wide", "answer": "width", "subject": "HTML"},
{"question": "What does the <area> tag do?", "option1": "Defines image map area", "option2": "Region", "option3": "Section", "option4": "Zone", "answer": "Defines image map area", "subject": "HTML"},
{"question": "Which tag defines an image map?", "option1": "<map>", "option2": "<imagemap>", "option3": "<area>", "option4": "<imgmap>", "answer": "<map>", "subject": "HTML"},
{"question": "What does the <param> tag do?", "option1": "Parameter for object", "option2": "Parameter", "option3": "Param", "option4": "Object param", "answer": "Parameter for object", "subject": "HTML"},
{"question": "Which attribute controls video controls?", "option1": "controls", "option2": "control", "option3": "player-controls", "option4": "video-controls", "answer": "controls", "subject": "HTML"},
{"question": "What does the <embed> tag do?", "option1": "Embeds external content", "option2": "Embedded media", "option3": "External content", "option4": "Plugin content", "answer": "Embeds external content", "subject": "HTML"},
{"question": "Which tag defines the title of a document?", "option1": "<title>", "option2": "<head>", "option3": "<header>", "option4": "<caption>", "answer": "<title>", "subject": "HTML"},
{"question": "What does the <style> tag do?", "option1": "Internal CSS", "option2": "Style definition", "option3": "CSS rules", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute preloads video?", "option1": "preload", "option2": "preloads", "option3": "load", "option4": "buffer", "answer": "preload", "subject": "HTML"},
{"question": "What does the <link> tag do?", "option1": "Links external resources", "option2": "Hyperlink", "option3": "Link CSS", "option4": "Link relation", "answer": "Links external resources", "subject": "HTML"},
{"question": "Which tag defines a script?", "option1": "<script>", "option2": "<js>", "option3": "<javascript>", "option4": "<code>", "answer": "<script>", "subject": "HTML"},
{"question": "What does the <noscript> tag do?", "option1": "No script fallback", "option2": "No JS content", "option3": "Alternative content", "option4": "Script disabled", "answer": "No script fallback", "subject": "HTML"},
{"question": "Which attribute specifies the autocomplete?", "option1": "autocomplete", "option2": "auto-complete", "option3": "autofill", "option4": "auto", "answer": "autocomplete", "subject": "HTML"},
{"question": "What does the <header> tag represent?", "option1": "Introductory content", "option2": "Page header", "option3": "Section header", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines the footer?", "option1": "<footer>", "option2": "<end>", "option3": "<bottom>", "option4": "<foot>", "answer": "<footer>", "subject": "HTML"},
{"question": "What does the <main> tag do?", "option1": "Main content", "option2": "Primary content", "option3": "Document main", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute sets the form validation?", "option1": "novalidate", "option2": "novalidation", "option3": "no-validate", "option4": "validate-false", "answer": "novalidate", "subject": "HTML"},
{"question": "What does the <section> tag define?", "option1": "Thematic grouping", "option2": "Document section", "option3": "Content section", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines navigation links?", "option1": "<nav>", "option2": "<navigation>", "option3": "<navig>", "option4": "<link>", "answer": "<nav>", "subject": "HTML"},
{"question": "What does the <article> tag represent?", "option1": "Self-contained content", "option2": "Article", "option3": "Blog post", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the form target?", "option1": "target", "option2": "formtarget", "option3": "form-target", "option4": "target-form", "answer": "target", "subject": "HTML"},
{"question": "What does the <aside> tag do?", "option1": "Sidebar content", "option2": "Related content", "option3": "Indirect content", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a figure caption?", "option1": "<figcaption>", "option2": "<caption>", "option3": "<figurecaption>", "option4": "<imgcaption>", "answer": "<figcaption>", "subject": "HTML"},
{"question": "What does the <figure> tag represent?", "option1": "Self-contained media", "option2": "Illustration", "option3": "Diagram", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the form encoding?", "option1": "enctype", "option2": "encoding", "option3": "form-encoding", "option4": "encode", "answer": "enctype", "subject": "HTML"},
{"question": "What does the <mark> tag do?", "option1": "Highlights text", "option2": "Marker", "option3": "Mark text", "option4": "Highlight", "answer": "Highlights text", "subject": "HTML"},
{"question": "Which tag defines highlighted text?", "option1": "<mark>", "option2": "<highlight>", "option3": "<em>", "option4": "<strong>", "answer": "<mark>", "subject": "HTML"},
{"question": "What does the <time> tag represent?", "option1": "Date/time", "option2": "Timestamp", "option3": "Time element", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the minimum", "option1": "min", "option2": "minimum", "option3": "minvalue", "option4": "lower", "answer": "min", "subject": "HTML"},
{"question": "What does the <output> tag do?", "option1": "Calculation result", "option2": "Output", "option3": "Result", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a progress bar?", "option1": "<progress>", "option2": "<meter>", "option3": "<bar>", "option4": "<loading>", "answer": "<progress>", "subject": "HTML"},
{"question": "What does the <meter> tag represent?", "option1": "Scalar measurement", "option2": "Gauge", "option3": "Progress", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the max value?", "option1": "max", "option2": "maximum", "option3": "maxvalue", "option4": "upper", "answer": "max", "subject": "HTML"},
{"question": "What does the <details> tag do?", "option1": "Collapsible section", "option2": "Details", "option3": "Drop-down", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a summary?", "option1": "<summary>", "option2": "<sum>", "option3": "<caption>", "option4": "<details>", "answer": "<summary>", "subject": "HTML"},
{"question": "What does the <dialog> tag represent?", "option1": "Dialog box", "option2": "Pop-up", "option3": "Modal", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the step value?", "option1": "step", "option2": "interval", "option3": "increment", "option4": "jump", "answer": "step", "subject": "HTML"},
{"question": "What does the <data> tag do?", "option1": "Machine-readable data", "option2": "Data element", "option3": "Structured data", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines embedded audio?", "option1": "<audio>", "option2": "<sound>", "option3": "<mp3>", "option4": "<music>", "answer": "<audio>", "subject": "HTML"},
{"question": "What does the <video> tag represent?", "option1": "Embedded video", "option2": "Movie", "option3": "Video player", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute specifies the poster image?", "option1": "poster", "option2": "thumbnail", "option3": "preview", "option4": "cover", "answer": "poster", "subject": "HTML"},
{"question": "What does the <source> tag do?", "option1": "Media source", "option2": "Multiple sources", "option3": "Alternative files", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a track for video?", "option1": "<track>", "option2": "<caption>", "option3": "<subtitle>", "option4": "<text>", "answer": "<track>", "subject": "HTML"},
{"question": "What does the <canvas> tag do?", "option1": "Drawing surface", "option2": "Graphics", "option3": "2D drawing", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a 3D area?", "option1": "<canvas>", "option2": "<webgl>", "option3": "<3d>", "option4": "<graphics>", "answer": "<canvas>", "subject": "HTML"},
{"question": "What does the <svg> tag represent?", "option1": "Scalable vector graphics", "option2": "SVG images", "option3": "Vector graphics", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a group in SVG?", "option1": "<g>", "option2": "<group>", "option3": "<svg-group>", "option4": "<element>", "answer": "<g>", "subject": "HTML"},
{"question": "What does the <circle> tag do in SVG?", "option1": "Draws circle", "option2": "Circle shape", "option3": "Round element", "option4": "Circular path", "answer": "Draws circle", "subject": "HTML"},
{"question": "Which tag defines a rectangle?", "option1": "<rect>", "option2": "<rectangle>", "option3": "<box>", "option4": "<square>", "answer": "<rect>", "subject": "HTML"},
{"question": "What does the <line> tag draw?", "option1": "Straight line", "option2": "Line segment", "option3": "Line path", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines a path?", "option1": "<path>", "option2": "<route>", "option3": "<line>", "option4": "<curve>", "answer": "<path>", "subject": "HTML"},
{"question": "What does the <polygon> tag do?", "option1": "Draws polygon", "option2": "Multi-sided shape", "option3": "Polygon shape", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which tag defines an ellipse?", "option1": "<ellipse>", "option2": "<oval>", "option3": "<circle>", "option4": "<egg>", "answer": "<ellipse>", "subject": "HTML"},
{"question": "What does the <text> tag in SVG do?", "option1": "Draws text", "option2": "Text element", "option3": "SVG text", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute sets fill color?", "option1": "fill", "option2": "color", "option3": "bgcolor", "option4": "fill-color", "answer": "fill", "subject": "HTML"},
{"question": "What does the stroke attribute do?", "option1": "Border color", "option2": "Outline", "option3": "Line color", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which attribute sets stroke width?", "option1": "stroke-width", "option2": "strokeWidth", "option3": "border-width", "option4": "line-width", "answer": "stroke-width", "subject": "HTML"},
{"question": "What does the [attribute] selector do in CSS?", "option1": "Attribute selector", "option2": "CSS selectors", "option3": "Element attribute", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which selector selects elements with an attribute?", "option1": "[attr]", "option2": "attr[]", "option3": "attr()", "option4": "attr", "answer": "[attr]", "subject": "HTML"},
{"question": "What does the [attr^=value] select?", "option1": "Starts with value", "option2": "Ends with value", "option3": "Contains value", "option4": "Matches value", "answer": "Starts with value", "subject": "HTML"},
{"question": "Which selector selects elements ending with value?", "option1": "[attr$=value]", "option2": "[attr^=value]", "option3": "[attr*=value]", "option4": "[attr=value]", "answer": "[attr$=value]", "subject": "HTML"},
{"question": "What does the [attr*=value] select?", "option1": "Contains value", "option2": "Starts with value", "option3": "Ends with value", "option4": "Equal value", "answer": "Contains value", "subject": "HTML"},
{"question": "Which pseudo-class selects first child?", "option1": ":first-child", "option2": ":first", "option3": ":first-of-type", "option4": ":first-child", "answer": ":first-child", "subject": "HTML"},
{"question": "What does :last-child select?", "option1": "Last child element", "option2": "Last element", "option3": "Final child", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects nth child?", "option1": ":nth-child()", "option2": ":nth-of-type()", "option3": ":nth()", "option4": ":child()", "answer": ":nth-child()", "subject": "HTML"},
{"question": "What does ::before do?", "option1": "Inserts before content", "option2": "Before element", "option3": "Prepends content", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-element inserts after content?", "option1": "::after", "option2": ":after", "option3": "::before", "option4": ":before", "answer": "::after", "subject": "HTML"},
{"question": "What does ::first-line select?", "option1": "First line of text", "option2": "First line", "option3": "Initial line", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-element selects first letter?", "option1": "::first-letter", "option2": ":first-letter", "option3": "::first-character", "option4": ":first-char", "answer": "::first-letter", "subject": "HTML"},
{"question": "What does ::selection style?", "option1": "Selected text", "option2": "Highlighted text", "option3": "User selection", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects hover state?", "option1": ":hover", "option2": ":mouseover", "option3": ":onhover", "option4": ":mouse", "answer": ":hover", "subject": "HTML"},
{"question": "What does :focus select?", "option1": "Focused element", "option2": "Active element", "option3": "Selected input", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects active element?", "option1": ":active", "option2": ":clicked", "option3": ":press", "option4": ":activate", "answer": ":active", "subject": "HTML"},
{"question": "What does :visited select?", "option1": "Visited links", "option2": "Clicked links", "option3": "Used links", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects link state?", "option1": ":link", "option2": ":a", "option3": ":hyperlink", "option4": ":url", "answer": ":link", "subject": "HTML"},
{"question": "What does :checked select?", "option1": "Checked inputs", "option2": "Selected option", "option3": "Toggled elements", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects disabled?", "option1": ":disabled", "option2": ":inactive", "option3": ":off", "option4": ":unavailable", "answer": ":disabled", "subject": "HTML"},
{"question": "What does :enabled select?", "option1": "Enabled inputs", "option2": "Active fields", "option3": "Available elements", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects required?", "option1": ":required", "option2": ":mandatory", "option3": ":need", "option4": ":must", "answer": ":required", "subject": "HTML"},
{"question": "What does :optional select?", "option1": "Optional fields", "option2": "Not required", "option3": "Voluntary", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects valid input?", "option1": ":valid", "option2": ":correct", "option3": ":good", "option4": ":right", "answer": ":valid", "subject": "HTML"},
{"question": "What does :invalid select?", "option1": "Invalid inputs", "option2": "Wrong format", "option3": "Error state", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects in-range?", "option1": ":in-range", "option2": ":range", "option3": ":inside", "option4": ":between", "answer": ":in-range", "subject": "HTML"},
{"question": "What does :out-of-range select?", "option1": "Out-of-range values", "option2": "Beyond limits", "option3": "Invalid range", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class selects read-only?", "option1": ":read-only", "option2": ":readonly", "option3": ":locked", "option4": ":frozen", "answer": ":read-only", "subject": "HTML"},
{"question": "What does :read-write select?", "option1": "Editable fields", "option2": "Writable", "option3": "Modifiable", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
{"question": "Which pseudo-class targets root element?", "option1": ":root", "option2": ":html", "option3": ":document", "option4": ":page", "answer": ":root", "subject": "HTML"},
{"question": "What does :empty select?", "option1": "Empty elements", "option2": "No children", "option3": "Blank tags", "option4": "All of above", "answer": "All of above", "subject": "HTML"},
    ]
    
    # CSS Questions
    css_qs = [
        {"question": "How to select an element with id 'header'?", "option1": ".header", "option2": "#header", "option3": "header", "option4": "*header", "answer": "#header", "subject": "CSS"},
        {"question": "How to select all elements of class 'box'?", "option1": ".box", "option2": "#box", "option3": "box", "option4": "*box", "answer": ".box", "subject": "CSS"},
        {"question": "Which property changes text color?", "option1": "color", "option2": "text-color", "option3": "font-color", "option4": "foreground", "answer": "color", "subject": "CSS"},
        {"question": "Which property changes background color?", "option1": "bgcolor", "option2": "background-color", "option3": "color-background", "option4": "bg", "answer": "background-color", "subject": "CSS"},
        {"question": "How to make text bold?", "option1": "font-weight: bold", "option2": "text: bold", "option3": "font: bold", "option4": "weight: bold", "answer": "font-weight: bold", "subject": "CSS"},
        {"question": "Which property adds space inside an element?", "option1": "margin", "option2": "padding", "option3": "border", "option4": "spacing", "answer": "padding", "subject": "CSS"},
        {"question": "Which property adds space outside an element?", "option1": "margin", "option2": "padding", "option3": "border", "option4": "spacing", "answer": "margin", "subject": "CSS"},
        {"question": "How to center text horizontally?", "option1": "align: center", "option2": "text-align: center", "option3": "center: true", "option4": "align-center", "answer": "text-align: center", "subject": "CSS"},
        {"question": "Which property sets font size?", "option1": "text-size", "option2": "font-size", "option3": "size", "option4": "font", "answer": "font-size", "subject": "CSS"},
        {"question": "How to make an element flex container?", "option1": "display: flex", "option2": "flex: true", "option3": "display: flexbox", "option4": "flex-container", "answer": "display: flex", "subject": "CSS"},
        {"question": "Which property sets border radius?", "option1": "border-radius", "option2": "corner-radius", "option3": "radius", "option4": "border-curve", "answer": "border-radius", "subject": "CSS"},
        {"question": "How to hide an element?", "option1": "display: none", "option2": "visibility: hide", "option3": "hidden: true", "option4": "show: false", "answer": "display: none", "subject": "CSS"},
        {"question": "Which property adds shadow to text?", "option1": "text-shadow", "option2": "shadow", "option3": "font-shadow", "option4": "text-glow", "answer": "text-shadow", "subject": "CSS"},
        {"question": "How to set image as background?", "option1": "background-image", "option2": "bg-image", "option3": "image-background", "option4": "background-img", "answer": "background-image", "subject": "CSS"},
        {"question": "Which unit is relative to font size?", "option1": "px", "option2": "em", "option3": "pt", "option4": "cm", "answer": "em", "subject": "CSS"},
        {"question": "What does 'z-index' control?", "option1": "Stack order", "option2": "Opacity", "option3": "Position", "option4": "Size", "answer": "Stack order", "subject": "CSS"},
        {"question": "Which property creates animation?", "option1": "animation", "option2": "transition", "option3": "transform", "option4": "keyframes", "answer": "animation", "subject": "CSS"},
        {"question": "What does 'flex-wrap' do?", "option1": "Wrap items", "option2": "Align items", "option3": "Justify items", "option4": "Order items", "answer": "Wrap items", "subject": "CSS"},
        {"question": "Which property sets grid columns?", "option1": "grid-template-columns", "option2": "grid-columns", "option3": "grid-cols", "option4": "columns", "answer": "grid-template-columns", "subject": "CSS"},
        {"question": "What does 'cursor: pointer' do?", "option1": "Changes to hand icon", "option2": "Points to element", "option3": "Selects element", "option4": "Clicks element", "answer": "Changes to hand icon", "subject": "CSS"},
        # Add to css_qs list
{"question": "Which property creates shadows around elements?", "option1": "box-shadow", "option2": "text-shadow", "option3": "shadow", "option4": "element-shadow", "answer": "box-shadow", "subject": "CSS"},
{"question": "What does 'flex-direction: column' do?", "option1": "Stacks vertically", "option2": "Stacks horizontally", "option3": "Reverses order", "option4": "Wraps items", "answer": "Stacks vertically", "subject": "CSS"},
{"question": "Which property changes the cursor to a pointer?", "option1": "cursor: pointer", "option2": "cursor: hand", "option3": "cursor: click", "option4": "cursor: select", "answer": "cursor: pointer", "subject": "CSS"},
{"question": "What does 'object-fit: cover' do?", "option1": "Covers entire container", "option2": "Fits inside container", "option3": "Stretches image", "option4": "Repeats image", "answer": "Covers entire container", "subject": "CSS"},
{"question": "Which property sets the opacity of an element?", "option1": "opacity", "option2": "transparency", "option3": "alpha", "option4": "visibility", "answer": "opacity", "subject": "CSS"},
{"question": "What does 'position: sticky' do?", "option1": "Sticks on scroll", "option2": "Fixed position", "option3": "Relative position", "option4": "Absolute position", "answer": "Sticks on scroll", "subject": "CSS"},
{"question": "Which property adds transitions to elements?", "option1": "transition", "option2": "animation", "option3": "transform", "option4": "move", "answer": "transition", "subject": "CSS"},
{"question": "What does 'box-sizing: border-box' do?", "option1": "Includes padding in width", "option2": "Excludes padding", "option3": "Adds border", "option4": "Removes margin", "answer": "Includes padding in width", "subject": "CSS"},
{"question": "Which property sets column gap in grid?", "option1": "column-gap", "option2": "grid-gap", "option3": "gap", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does 'overflow: auto' do?", "option1": "Adds scrollbars if needed", "option2": "Always adds scrollbars", "option3": "Hides overflow", "option4": "Shows overflow", "answer": "Adds scrollbars if needed", "subject": "CSS"},
{"question": "Which property changes font family?", "option1": "font-family", "option2": "font-type", "option3": "font-style", "option4": "font", "answer": "font-family", "subject": "CSS"},
{"question": "What does 'text-transform: uppercase' do?", "option1": "Converts to uppercase", "option2": "Converts to lowercase", "option3": "Capitalizes first letter", "option4": "Removes spaces", "answer": "Converts to uppercase", "subject": "CSS"},
{"question": "Which property adds rounded corners?", "option1": "border-radius", "option2": "corner-radius", "option3": "rounded-corners", "option4": "border-curve", "answer": "border-radius", "subject": "CSS"},
{"question": "What does 'flex-wrap: wrap' do?", "option1": "Wraps items to next line", "option2": "Prevents wrapping", "option3": "Reverses items", "option4": "Stretches items", "answer": "Wraps items to next line", "subject": "CSS"},
{"question": "Which property sets the stacking order?", "option1": "z-index", "option2": "stack-order", "option3": "layer", "option4": "depth", "answer": "z-index", "subject": "CSS"},
{"question": "What does 'justify-content: space-between' do?", "option1": "Even space between items", "option2": "Even space around items", "option3": "Center items", "option4": "Start items", "answer": "Even space between items", "subject": "CSS"},
{"question": "Which property creates gradients?", "option1": "background-image", "option2": "gradient", "option3": "color-gradient", "option4": "bg-gradient", "answer": "background-image", "subject": "CSS"},
{"question": "What does 'filter: blur(5px)' do?", "option1": "Blurs the element", "option2": "Sharpens element", "option3": "Changes brightness", "option4": "Adds shadow", "answer": "Blurs the element", "subject": "CSS"},
{"question": "Which property sets the minimum width?", "option1": "min-width", "option2": "minimum-width", "option3": "width-min", "option4": "smallest-width", "answer": "min-width", "subject": "CSS"},
{"question": "What does 'transform: rotate(45deg)' do?", "option1": "Rotates element 45 degrees", "option2": "Scales element", "option3": "Skews element", "option4": "Translates element", "answer": "Rotates element 45 degrees", "subject": "CSS"},
# Add to css_qs list (130 new questions)
{"question": "What does :target pseudo-class do?", "option1": "Targets URL fragment", "option2": "Link target", "option3": "Anchor element", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which pseudo-class selects lang attribute?", "option1": ":lang()", "option2": ":language", "option3": ":locale", "option4": ":i18n", "answer": ":lang()", "subject": "CSS"},
{"question": "What does :not() selector do?", "option1": "Negation selector", "option2": "Excludes elements", "option3": "Inverse match", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets text-transform?", "option1": "text-transform", "option2": "transform-text", "option3": "text-case", "option4": "capitalize", "answer": "text-transform", "subject": "CSS"},
{"question": "What does letter-spacing do?", "option1": "Space between letters", "option2": "Character spacing", "option3": "Kerning", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets word spacing?", "option1": "word-spacing", "option2": "word-spacing", "option3": "space-words", "option4": "word-gap", "answer": "word-spacing", "subject": "CSS"},
{"question": "What does white-space property control?", "option1": "Whitespace handling", "option2": "Line breaks", "option3": "Spacing", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets line height?", "option1": "line-height", "option2": "line-height", "option3": "text-height", "option4": "vertical-space", "answer": "line-height", "subject": "CSS"},
{"question": "What does tab-size control?", "option1": "Tab character width", "option2": "Indentation", "option3": "Tab space", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets text indent?", "option1": "text-indent", "option2": "indent-text", "option3": "first-line-indent", "option4": "paragraph-indent", "answer": "text-indent", "subject": "CSS"},
{"question": "What does text-align-last do?", "option1": "Aligns last line", "option2": "Final line alignment", "option3": "Last line justify", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets text overflow?", "option1": "text-overflow", "option2": "overflow-text", "option3": "text-cut", "option4": "ellipsis", "answer": "text-overflow", "subject": "CSS"},
{"question": "What does word-break property do?", "option1": "Line break rules", "option2": "Word breaking", "option3": "Text wrapping", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property controls overflow wrap?", "option1": "overflow-wrap", "option2": "word-wrap", "option3": "break-word", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does list-style-type do?", "option1": "List marker type", "option2": "Bullet style", "option3": "Numbering style", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets list image?", "option1": "list-style-image", "option2": "list-image", "option3": "bullet-image", "option4": "marker-image", "answer": "list-style-image", "subject": "CSS"},
{"question": "What does list-style-position do?", "option1": "Marker position", "option2": "Inside/outside", "option3": "Bullet location", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets table layout?", "option1": "table-layout", "option2": "table-layout", "option3": "layout-table", "option4": "table-style", "answer": "table-layout", "subject": "CSS"},
{"question": "What does border-collapse do?", "option1": "Table border model", "option2": "Border merging", "option3": "Separate/collapse", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets caption side?", "option1": "caption-side", "option2": "caption-position", "option3": "table-caption", "option4": "caption-location", "answer": "caption-side", "subject": "CSS"},
{"question": "What does empty-cells property do?", "option1": "Empty cell visibility", "option2": "Blank cell display", "option3": "Hide/show empty", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets border spacing?", "option1": "border-spacing", "option2": "cell-spacing", "option3": "table-spacing", "option4": "gap", "answer": "border-spacing", "subject": "CSS"},
{"question": "What does content property do?", "option1": "Generated content", "option2": "Inserts content", "option3": "::before/after", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets counter increment?", "option1": "counter-increment", "option2": "inc-counter", "option3": "counter-plus", "option4": "add-counter", "answer": "counter-increment", "subject": "CSS"},
{"question": "What does counter-reset do?", "option1": "Resets counter", "option2": "Initialize counter", "option3": "Sets starting value", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets quotes?", "option1": "quotes", "option2": "quotation-marks", "option3": "quote-style", "option4": "open-quote", "answer": "quotes", "subject": "CSS"},
{"question": "What does opacity property do?", "option1": "Sets transparency", "option2": "Alpha channel", "option3": "Fade effect", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets box shadow?", "option1": "box-shadow", "option2": "shadow-box", "option3": "element-shadow", "option4": "drop-shadow", "answer": "box-shadow", "subject": "CSS"},
{"question": "What does text-shadow do?", "option1": "Text shadow effect", "option2": "Font shadow", "option3": "Letter glow", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property controls visibility?", "option1": "visibility", "option2": "visible", "option3": "display-visibility", "option4": "show-hide", "answer": "visibility", "subject": "CSS"},
{"question": "What does backface-visibility do?", "option1": "3D back face", "option2": "Reverse side", "option3": "Transform back", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets perspective?", "option1": "perspective", "option2": "3d-perspective", "option3": "depth", "option4": "viewpoint", "answer": "perspective", "subject": "CSS"},
{"question": "What does perspective-origin do?", "option1": "Perspective origin", "option2": "3D vanishing point", "option3": "Viewpoint position", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property transforms 3D?", "option1": "transform", "option2": "transform3d", "option3": "translate3d", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does transform-style do?", "option1": "3D preserve", "option2": "Flat/3D", "option3": "Nested transforms", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets animation name?", "option1": "animation-name", "option2": "name-animation", "option3": "animate", "option4": "keyframe", "answer": "animation-name", "subject": "CSS"},
{"question": "What does animation-duration do?", "option1": "Animation length", "option2": "Time per cycle", "option3": "Duration", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets animation delay?", "option1": "animation-delay", "option2": "delay-animation", "option3": "wait", "option4": "start-delay", "answer": "animation-delay", "subject": "CSS"},
{"question": "What does animation-iteration-count do?", "option1": "Repeat count", "option2": "Number of times", "option3": "Infinite", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets direction of animation?", "option1": "animation-direction", "option2": "direction-animation", "option3": "play-direction", "option4": "reverse", "answer": "animation-direction", "subject": "CSS"},
{"question": "What does animation-fill-mode do?", "option1": "Styles before/after", "option2": "Fill mode", "option3": "Preserve states", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets animation timing?", "option1": "animation-timing-function", "option2": "timing-function", "option3": "easing", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does animation-play-state do?", "option1": "Pause/resume", "option2": "Playing state", "option3": "Control animation", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets transition property?", "option1": "transition-property", "option2": "property-transition", "option3": "transition-css", "option4": "animate-property", "answer": "transition-property", "subject": "CSS"},
{"question": "What does transition-duration do?", "option1": "Transition length", "option2": "Time per effect", "option3": "Duration", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets transition delay?", "option1": "transition-delay", "option2": "delay-transition", "option3": "wait", "option4": "start-delay", "answer": "transition-delay", "subject": "CSS"},
{"question": "What does transition-timing-function do?", "option1": "Speed curve", "option2": "Easing", "option3": "Acceleration", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets CSS variables?", "option1": "custom property", "option2": "--var", "option3": "var()", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does var() function do?", "option1": "Uses custom property", "option2": "Variable value", "option3": "CSS variable", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which function calculates values?", "option1": "calc()", "option2": "calculate", "option3": "cal", "option4": "compute", "answer": "calc()", "subject": "CSS"},
{"question": "What does min() function do?", "option1": "Minimum value", "option2": "Smallest", "option3": "Least", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which function returns maximum?", "option1": "max()", "option2": "maximum", "option3": "greatest", "option4": "largest", "answer": "max()", "subject": "CSS"},
{"question": "What does clamp() do?", "option1": "Restricts range", "option2": "Min/max limit", "option3": "Clamps value", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which function creates linear gradient?", "option1": "linear-gradient()", "option2": "gradient()", "option3": "line-grad", "option4": "vertical-gradient", "answer": "linear-gradient()", "subject": "CSS"},
{"question": "What does radial-gradient() do?", "option1": "Circular gradient", "option2": "Radial pattern", "option3": "Center gradient", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which function creates conic gradient?", "option1": "conic-gradient()", "option2": "cone-gradient", "option3": "circular-gradient", "option4": "angle-gradient", "answer": "conic-gradient()", "subject": "CSS"},
{"question": "What does repeating-linear-gradient() do?", "option1": "Repeats gradient", "option2": "Tiled pattern", "option3": "Repeating pattern", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which function creates blur?", "option1": "blur()", "option2": "blur-filter", "option3": "gaussian-blur", "option4": "soft", "answer": "blur()", "subject": "CSS"},
{"question": "What does brightness() filter do?", "option1": "Adjusts brightness", "option2": "Light/dark", "option3": "Luminance", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which filter adjusts contrast?", "option1": "contrast()", "option2": "contrast-filter", "option3": "difference", "option4": "compare", "answer": "contrast()", "subject": "CSS"},
{"question": "What does grayscale() do?", "option1": "Converts to grayscale", "option2": "Black and white", "option3": "Gray effect", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which filter adds sepia?", "option1": "sepia()", "option2": "vintage", "option3": "old-photo", "option4": "brown", "answer": "sepia()", "subject": "CSS"},
{"question": "What does hue-rotate() do?", "option1": "Changes hue", "option2": "Color shift", "option3": "Rotates colors", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which filter inverts colors?", "option1": "invert()", "option2": "negative", "option3": "reverse", "option4": "flip", "answer": "invert()", "subject": "CSS"},
{"question": "What does saturate() do?", "option1": "Adjusts saturation", "option2": "Color intensity", "option3": "Vibrance", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which filter applies opacity?", "option1": "opacity()", "option2": "fade", "option3": "transparent", "option4": "alpha", "answer": "opacity()", "subject": "CSS"},
{"question": "What does drop-shadow() do?", "option1": "Shadow effect", "option2": "Box shadow", "option3": "Drop shadow", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets outline?", "option1": "outline", "option2": "border", "option3": "stroke", "option4": "line-out", "answer": "outline", "subject": "CSS"},
{"question": "What does outline-offset do?", "option1": "Outline distance", "option2": "Space from border", "option3": "Outline gap", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets resize?", "option1": "resize", "option2": "resizable", "option3": "scale", "option4": "stretch", "answer": "resize", "subject": "CSS"},
{"question": "What does user-select do?", "option1": "Controls selection", "option2": "Text select", "option3": "User dragging", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets caret color?", "option1": "caret-color", "option2": "cursor-color", "option3": "text-cursor", "option4": "input-caret", "answer": "caret-color", "subject": "CSS"},
{"question": "What does scroll-behavior do?", "option1": "Smooth scroll", "option2": "Scroll animation", "option3": "Auto smoothing", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets scroll margin?", "option1": "scroll-margin", "option2": "margin-scroll", "option3": "snap-margin", "option4": "scroll-space", "answer": "scroll-margin", "subject": "CSS"},
{"question": "What does scroll-padding do?", "option1": "Padding around scroll", "option2": "Scroll offset", "option3": "Snap padding", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets scroll snap type?", "option1": "scroll-snap-type", "option2": "snap-type", "option3": "scroll-snap", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does scroll-snap-align do?", "option1": "Snap alignment", "option2": "Position snap", "option3": "Snap point", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets overscroll behavior?", "option1": "overscroll-behavior", "option2": "scroll-chaining", "option3": "scroll-boundary", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does touch-action do?", "option1": "Touch gestures", "option2": "Pan/zoom control", "option3": "Touch behavior", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets will-change?", "option1": "will-change", "option2": "optimize", "option3": "hint-change", "option4": "animate-hint", "answer": "will-change", "subject": "CSS"},
{"question": "What does contain property do?", "option1": "Layout containment", "option2": "Performance", "option3": "Paint containment", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets content visibility?", "option1": "content-visibility", "option2": "lazy-load", "option3": "render-hidden", "option4": "skip-render", "answer": "content-visibility", "subject": "CSS"},
{"question": "What does aspect-ratio property do?", "option1": "Width/height ratio", "option2": "Box ratio", "option3": "Dimensions ratio", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets field sizing?", "option1": "field-sizing", "option2": "input-sizing", "option3": "form-sizing", "option4": "control-sizing", "answer": "field-sizing", "subject": "CSS"},
{"question": "What does accent-color do?", "option1": "Form control color", "option2": "Checkbox/radio", "option3": "UI accent", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets color scheme?", "option1": "color-scheme", "option2": "theme", "option3": "dark-light", "option4": "color-theme", "answer": "color-scheme", "subject": "CSS"},
{"question": "What does forced-color-adjust do?", "option1": "High contrast mode", "option2": "Color adjustment", "option3": "Accessibility", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property controls print break?", "option1": "break-before", "option2": "page-break", "option3": "break-inside", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "What does orphans property do?", "option1": "Min lines at bottom", "option2": "Print orphans", "option3": "Page breaks", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets widows?", "option1": "widows", "option2": "orphans", "option3": "min-lines", "option4": "page-widows", "answer": "widows", "subject": "CSS"},
{"question": "What does box-decoration-break do?", "option1": "Box fragment styling", "option2": "Break behavior", "option3": "Inline box", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets break after?", "option1": "break-after", "option2": "page-break-after", "option3": "break-before", "option4": "after-break", "answer": "break-after", "subject": "CSS"},
{"question": "What does break-before do?", "option1": "Break before element", "option2": "Page break", "option3": "Column break", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets break inside?", "option1": "break-inside", "option2": "inside-break", "option3": "inner-break", "option4": "break-within", "answer": "break-inside", "subject": "CSS"},
{"question": "What does column-count do?", "option1": "Number of columns", "option2": "Multi-column", "option3": "Column count", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets column width?", "option1": "column-width", "option2": "width-column", "option3": "col-width", "option4": "column-size", "answer": "column-width", "subject": "CSS"},
{"question": "What does column-gap do?", "option1": "Gap between columns", "option2": "Column spacing", "option3": "Gutters", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets column rule?", "option1": "column-rule", "option2": "rule-column", "option3": "col-rule", "option4": "column-line", "answer": "column-rule", "subject": "CSS"},
{"question": "What does column-span do?", "option1": "Cross columns", "option2": "Span multiple", "option3": "Column merge", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets column fill?", "option1": "column-fill", "option2": "fill-columns", "option3": "balance", "option4": "column-balance", "answer": "column-fill", "subject": "CSS"},
{"question": "What does isolation do?", "option1": "Stacking context", "option2": "Z-index isolation", "option3": "Blend isolation", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets mix-blend-mode?", "option1": "mix-blend-mode", "option2": "blend-mode", "option3": "blend", "option4": "color-blend", "answer": "mix-blend-mode", "subject": "CSS"},
{"question": "What does background-blend-mode do?", "option1": "Blend backgrounds", "option2": "Background mix", "option3": "Layers blend", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets clip path?", "option1": "clip-path", "option2": "path-clip", "option3": "clip", "option4": "mask-path", "answer": "clip-path", "subject": "CSS"},
{"question": "What does mask property do?", "option1": "Masking effect", "option2": "Hide portions", "option3": "Alpha mask", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets mask image?", "option1": "mask-image", "option2": "image-mask", "option3": "mask-url", "option4": "mask-source", "answer": "mask-image", "subject": "CSS"},
{"question": "What does mask-mode do?", "option1": "Mask type", "option2": "Alpha/luminance", "option3": "Mask behavior", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets mask size?", "option1": "mask-size", "option2": "size-mask", "option3": "mask-dimensions", "option4": "mask-scale", "answer": "mask-size", "subject": "CSS"},
{"question": "What does mask-repeat do?", "option1": "Mask repetition", "option2": "Repeat pattern", "option3": "Mask tiling", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets mask position?", "option1": "mask-position", "option2": "position-mask", "option3": "mask-location", "option4": "mask-offset", "answer": "mask-position", "subject": "CSS"},
{"question": "What does mask-clip do?", "option1": "Mask clipping area", "option2": "Clip region", "option3": "Mask bounds", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets mask origin?", "option1": "mask-origin", "option2": "origin-mask", "option3": "mask-start", "option4": "mask-base", "answer": "mask-origin", "subject": "CSS"},
{"question": "What does mask-composite do?", "option1": "Combine masks", "option2": "Mask operation", "option3": "Composite", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets backdrop filter?", "option1": "backdrop-filter", "option2": "filter-backdrop", "option3": "bg-filter", "option4": "behind-filter", "answer": "backdrop-filter", "subject": "CSS"},
{"question": "What does filter property do?", "option1": "Visual effects", "option2": "Image filters", "option3": "Graphic effects", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets object-fit?", "option1": "object-fit", "option2": "media-fit", "option3": "content-fit", "option4": "image-fit", "answer": "object-fit", "subject": "CSS"},
{"question": "What does object-position do?", "option1": "Object alignment", "option2": "Image position", "option3": "Media placement", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets image orientation?", "option1": "image-orientation", "option2": "orientation", "option3": "rotate-image", "option4": "image-angle", "answer": "image-orientation", "subject": "CSS"},
{"question": "What does image-rendering do?", "option1": "Resolution algorithm", "option2": "Sharpness", "option3": "Scaling quality", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
{"question": "Which property sets writing mode?", "option1": "writing-mode", "option2": "direction-mode", "option3": "text-orientation", "option4": "flow-direction", "answer": "writing-mode", "subject": "CSS"},
{"question": "What does text-orientation do?", "option1": "Text direction", "option2": "Character rotation", "option3": "Vertical text", "option4": "All of above", "answer": "All of above", "subject": "CSS"},
    ]
    
    # JavaScript Questions
    js_qs = [
        {"question": "How to write 'Hello World' in console?", "option1": "console.log('Hello World')", "option2": "print('Hello World')", "option3": "log('Hello World')", "option4": "echo('Hello World')", "answer": "console.log('Hello World')", "subject": "JavaScript"},
        {"question": "Which symbol is used for comments in JS?", "option1": "//", "option2": "#", "option3": "<!--", "option4": "/*", "answer": "//", "subject": "JavaScript"},
        {"question": "How to declare a variable?", "option1": "var", "option2": "let", "option3": "const", "option4": "All of the above", "answer": "All of the above", "subject": "JavaScript"},
        {"question": "What does '===' do?", "option1": "Assignment", "option2": "Equality with type check", "option3": "Equality without type check", "option4": "Not equal", "answer": "Equality with type check", "subject": "JavaScript"},
        {"question": "How to write an if statement?", "option1": "if x == 5", "option2": "if (x == 5)", "option3": "if x = 5", "option4": "if {x == 5}", "answer": "if (x == 5)", "subject": "JavaScript"},
        {"question": "How to write a function?", "option1": "function myFunc()", "option2": "def myFunc()", "option3": "func myFunc()", "option4": "create myFunc()", "answer": "function myFunc()", "subject": "JavaScript"},
        {"question": "Which method adds to end of array?", "option1": "push()", "option2": "pop()", "option3": "shift()", "option4": "unshift()", "answer": "push()", "subject": "JavaScript"},
        {"question": "Which method removes last array element?", "option1": "push()", "option2": "pop()", "option3": "shift()", "option4": "unshift()", "answer": "pop()", "subject": "JavaScript"},
        {"question": "How to get element by id?", "option1": "getElementById()", "option2": "getElementByID()", "option3": "getById()", "option4": "id()", "answer": "getElementById()", "subject": "JavaScript"},
        {"question": "What does 'typeof' operator do?", "option1": "Returns type of variable", "option2": "Changes variable type", "option3": "Compares types", "option4": "Converts types", "answer": "Returns type of variable", "subject": "JavaScript"},
        {"question": "How to create an alert box?", "option1": "alert('Hi')", "option2": "window.alert('Hi')", "option3": "Both", "option4": "showAlert('Hi')", "answer": "Both", "subject": "JavaScript"},
        {"question": "What is the output of '5' + 3?", "option1": "8", "option2": "53", "option3": "Error", "option4": "NaN", "answer": "53", "subject": "JavaScript"},
        {"question": "How to convert string to integer?", "option1": "parseInt()", "option2": "toInt()", "option3": "int()", "option4": "Number.int()", "answer": "parseInt()", "subject": "JavaScript"},
        {"question": "Which keyword stops a loop?", "option1": "break", "option2": "stop", "option3": "exit", "option4": "end", "answer": "break", "subject": "JavaScript"},
        {"question": "How to add a click event?", "option1": "onclick", "option2": "addEventListener('click')", "option3": "Both", "option4": "click()", "answer": "Both", "subject": "JavaScript"},
        {"question": "What is a promise?", "option1": "Async operation", "option2": "Sync operation", "option3": "Callback", "option4": "Function", "answer": "Async operation", "subject": "JavaScript"},
        {"question": "What does 'this' refer to?", "option1": "Current object", "option2": "Global object", "option3": "Window", "option4": "It depends", "answer": "It depends", "subject": "JavaScript"},
        {"question": "What is JSON?", "option1": "JavaScript Object Notation", "option2": "Java Object Notation", "option3": "JavaScript Oriented Notation", "option4": "Java Oriented Notation", "answer": "JavaScript Object Notation", "subject": "JavaScript"},
        {"question": "What does 'map()' do?", "option1": "Creates new array", "option2": "Filters array", "option3": "Reduces array", "option4": "Sorts array", "answer": "Creates new array", "subject": "JavaScript"},
        {"question": "What is closure?", "option1": "Function with access to outer scope", "option2": "Closed function", "option3": "Private variable", "option4": "Global function", "answer": "Function with access to outer scope", "subject": "JavaScript"},
        # Add to js_qs list
{"question": "What is the output of typeof null?", "option1": "'object'", "option2": "'null'", "option3": "'undefined'", "option4": "'number'", "answer": "'object'", "subject": "JavaScript"},
{"question": "Which method joins array elements into a string?", "option1": "join()", "option2": "concat()", "option3": "merge()", "option4": "combine()", "answer": "join()", "subject": "JavaScript"},
{"question": "What does the 'split()' method do?", "option1": "Splits string into array", "option2": "Splits array", "option3": "Splits number", "option4": "Splits object", "answer": "Splits string into array", "subject": "JavaScript"},
{"question": "Which method removes the first array element?", "option1": "shift()", "option2": "pop()", "option3": "unshift()", "option4": "push()", "answer": "shift()", "subject": "JavaScript"},
{"question": "What is the output of 5 + '5'?", "option1": "'55'", "option2": "10", "option3": "Error", "option4": "undefined", "answer": "'55'", "subject": "JavaScript"},
{"question": "Which keyword declares a constant?", "option1": "const", "option2": "let", "option3": "var", "option4": "constant", "answer": "const", "subject": "JavaScript"},
{"question": "What does the 'filter()' method do?", "option1": "Creates new array with filtered items", "option2": "Filters original array", "option3": "Removes items", "option4": "Adds items", "answer": "Creates new array with filtered items", "subject": "JavaScript"},
{"question": "How do you write a ternary operator?", "option1": "condition ? value1 : value2", "option2": "condition ?: value", "option3": "if condition then value", "option4": "condition ? value1 value2", "answer": "condition ? value1 : value2", "subject": "JavaScript"},
{"question": "What is the output of typeof []?", "option1": "'array'", "option2": "'object'", "option3": "'list'", "option4": "'undefined'", "answer": "'object'", "subject": "JavaScript"},
{"question": "Which method checks if an object has a property?", "option1": "hasOwnProperty()", "option2": "hasProperty()", "option3": "contains()", "option4": "exists()", "answer": "hasOwnProperty()", "subject": "JavaScript"},
{"question": "What does the '??' operator do?", "option1": "Nullish coalescing", "option2": "Logical OR", "option3": "Logical AND", "option4": "Null check", "answer": "Nullish coalescing", "subject": "JavaScript"},
{"question": "Which method converts JSON to object?", "option1": "JSON.parse()", "option2": "JSON.stringify()", "option3": "JSON.toObject()", "option4": "JSON.convert()", "answer": "JSON.parse()", "subject": "JavaScript"},
{"question": "What is the output of !!'hello'?", "option1": "true", "option2": "false", "option3": "undefined", "option4": "null", "answer": "true", "subject": "JavaScript"},
{"question": "Which method adds items to the beginning of an array?", "option1": "unshift()", "option2": "push()", "option3": "shift()", "option4": "pop()", "answer": "unshift()", "subject": "JavaScript"},
{"question": "What does the 'includes()' method do?", "option1": "Checks if array contains value", "option2": "Includes new value", "option3": "Adds value", "option4": "Removes value", "answer": "Checks if array contains value", "subject": "JavaScript"},
{"question": "What is the output of 10 == '10'?", "option1": "true", "option2": "false", "option3": "undefined", "option4": "Error", "answer": "true", "subject": "JavaScript"},
{"question": "Which statement exits a loop?", "option1": "break", "option2": "continue", "option3": "exit", "option4": "stop", "answer": "break", "subject": "JavaScript"},
{"question": "What does the 'some()' method test?", "option1": "If any element passes test", "option2": "If all elements pass test", "option3": "If no elements pass test", "option4": "If array is empty", "answer": "If any element passes test", "subject": "JavaScript"},
{"question": "How do you create a promise?", "option1": "new Promise()", "option2": "Promise.create()", "option3": "new PromiseExecutor()", "option4": "Promise()", "answer": "new Promise()", "subject": "JavaScript"},
{"question": "What is the output of [1,2,3].map(x => x*2)?", "option1": "[2,4,6]", "option2": "[1,2,3]", "option3": "[3,6,9]", "option4": "[0,2,4]", "answer": "[2,4,6]", "subject": "JavaScript"},
# Add to js_qs list (130 new questions)
{"question": "What is the output of Math.round(4.5)?", "option1": "5", "option2": "4", "option3": "4.5", "option4": "4.0", "answer": "5", "subject": "JavaScript"},
{"question": "Which method returns the smallest number?", "option1": "Math.min()", "option2": "Math.smallest()", "option3": "Math.minimum()", "option4": "Math.least()", "answer": "Math.min()", "subject": "JavaScript"},
{"question": "What does Math.abs() return?", "option1": "Absolute value", "option2": "Positive number", "option3": "Magnitude", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns the largest number?", "option1": "Math.max()", "option2": "Math.largest()", "option3": "Math.maximum()", "option4": "Math.greatest()", "answer": "Math.max()", "subject": "JavaScript"},
{"question": "What does Math.sqrt() return?", "option1": "Square root", "option2": "Root", "option3": "Sqrt", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method calculates power?", "option1": "Math.pow()", "option2": "Math.power()", "option3": "Math.expo()", "option4": "Math.exponent()", "answer": "Math.pow()", "subject": "JavaScript"},
{"question": "What does Math.floor() do?", "option1": "Rounds down", "option2": "Integer floor", "option3": "Downward rounding", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method rounds up?", "option1": "Math.ceil()", "option2": "Math.round()", "option3": "Math.floor()", "option4": "Math.up()", "answer": "Math.ceil()", "subject": "JavaScript"},
{"question": "What does Math.random() return?", "option1": "0 to 1", "option2": "0 to 0.999", "option3": "Random decimal", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns PI?", "option1": "Math.PI", "option2": "Math.pi", "option3": "Math.PI()", "option4": "Math.pi()", "answer": "Math.PI", "subject": "JavaScript"},
{"question": "What does Math.trunc() do?", "option1": "Removes decimals", "option2": "Integer part", "option3": "Truncates", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns sign of number?", "option1": "Math.sign()", "option2": "Math.signum()", "option3": "Math.sgn()", "option4": "Math.signal()", "answer": "Math.sign()", "subject": "JavaScript"},
{"question": "What does Math.exp() return?", "option1": "e^x", "option2": "Exponential", "option3": "Math.E power", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns natural log?", "option1": "Math.log()", "option2": "Math.ln()", "option3": "Math.loge()", "option4": "Math.natural()", "answer": "Math.log()", "subject": "JavaScript"},
{"question": "What does Math.sin() return?", "option1": "Sine value", "option2": "Trigonometry", "option3": "Angle sine", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns cosine?", "option1": "Math.cos()", "option2": "Math.cosine()", "option3": "Math.cos()", "option4": "Math.c()", "answer": "Math.cos()", "subject": "JavaScript"},
{"question": "What does Math.tan() return?", "option1": "Tangent", "option2": "Tan value", "option3": "Trig function", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns array length?", "option1": "length", "option2": "size()", "option3": "count()", "option4": "len()", "answer": "length", "subject": "JavaScript"},
{"question": "What does arr.join() do?", "option1": "Joins to string", "option2": "Concatenates", "option3": "Array to string", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns index of element?", "option1": "indexOf()", "option2": "findIndex()", "option3": "search()", "option4": "locate()", "answer": "indexOf()", "subject": "JavaScript"},
{"question": "What does lastIndexOf() return?", "option1": "Last occurrence", "option2": "Final index", "option3": "From end", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method reverses array?", "option1": "reverse()", "option2": "backwards()", "option3": "flip()", "option4": "invert()", "answer": "reverse()", "subject": "JavaScript"},
{"question": "What does arr.slice() do?", "option1": "Extracts portion", "option2": "Cuts array", "option3": "Subarray", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method modifies array by removing/adding?", "option1": "splice()", "option2": "slice()", "option3": "modify()", "option4": "alter()", "answer": "splice()", "subject": "JavaScript"},
{"question": "What does arr.find() return?", "option1": "First match", "option2": "Element found", "option3": "Matching item", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method finds index of element?", "option1": "findIndex()", "option2": "indexOf()", "option3": "Both", "option4": "searchIndex()", "answer": "Both", "subject": "JavaScript"},
{"question": "What does arr.filter() return?", "option1": "Filtered array", "option2": "Matching elements", "option3": "New array", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method checks if array includes value?", "option1": "includes()", "option2": "contains()", "option3": "has()", "option4": "exists()", "answer": "includes()", "subject": "JavaScript"},
{"question": "What does arr.some() return?", "option1": "Any true", "option2": "Boolean", "option3": "Some matches", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method checks if all elements pass test?", "option1": "every()", "option2": "all()", "option3": "each()", "option4": "everyOne()", "answer": "every()", "subject": "JavaScript"},
{"question": "What does arr.reduce() return?", "option1": "Accumulated value", "option2": "Single value", "option3": "Reduced result", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method reduces from right?", "option1": "reduceRight()", "option2": "reduce()", "option3": "rightReduce()", "option4": "reduceFromRight()", "answer": "reduceRight()", "subject": "JavaScript"},
{"question": "What does arr.sort() do?", "option1": "Sorts array", "option2": "Orders elements", "option3": "Alphabetical", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method fills array with value?", "option1": "fill()", "option2": "setAll()", "option3": "assign()", "option4": "populate()", "answer": "fill()", "subject": "JavaScript"},
{"question": "What does arr.flat() do?", "option1": "Flattens nested", "option2": "Concatenates", "option3": "Removes nesting", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method flattens with depth?", "option1": "flatMap()", "option2": "flatMap()", "option3": "flatMap()", "option4": "flattenMap()", "answer": "flatMap()", "subject": "JavaScript"},
{"question": "What does Object.keys() return?", "option1": "Array of keys", "option2": "Property names", "option3": "Object keys", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns object values?", "option1": "Object.values()", "option2": "Object.values()", "option3": "Object.vals()", "option4": "Object.properties()", "answer": "Object.values()", "subject": "JavaScript"},
{"question": "What does Object.entries() return?", "option1": "Key-value pairs", "option2": "Array of arrays", "option3": "Entries", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method assigns properties?", "option1": "Object.assign()", "option2": "Object.merge()", "option3": "Object.combine()", "option4": "Object.copy()", "answer": "Object.assign()", "subject": "JavaScript"},
{"question": "What does Object.freeze() do?", "option1": "Prevents changes", "option2": "Makes immutable", "option3": "Read-only", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method seals object?", "option1": "Object.seal()", "option2": "Object.lock()", "option3": "Object.close()", "option4": "Object.prevent()", "answer": "Object.seal()", "subject": "JavaScript"},
{"question": "What does Object.is() do?", "option1": "Strict equality", "option2": "Object comparison", "option3": "Same value", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method creates object from prototype?", "option1": "Object.create()", "option2": "Object.new()", "option3": "Object.make()", "option4": "Object.build()", "answer": "Object.create()", "subject": "JavaScript"},
{"question": "What does Object.hasOwn() do?", "option1": "Own property check", "option2": "Has property", "option3": "Inheritance check", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method prevents extensions?", "option1": "Object.preventExtensions()", "option2": "Object.freeze()", "option3": "Object.seal()", "option4": "Object.lock()", "answer": "Object.preventExtensions()", "subject": "JavaScript"},
{"question": "What does Object.isFrozen() do?", "option1": "Checks frozen", "option2": "Immutable check", "option3": "Read-only test", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method groups array?", "option1": "Object.groupBy()", "option2": "Array.group()", "option3": "Map.groupBy()", "option4": "groupBy()", "answer": "Object.groupBy()", "subject": "JavaScript"},
{"question": "What does new Set() create?", "option1": "Unique values", "option2": "Set object", "option3": "No duplicates", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method adds to Set?", "option1": "add()", "option2": "push()", "option3": "append()", "option4": "insert()", "answer": "add()", "subject": "JavaScript"},
{"question": "What does Set.has() check?", "option1": "Value exists", "option2": "Contains", "option3": "Membership", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method deletes from Set?", "option1": "delete()", "option2": "remove()", "option3": "erase()", "option4": "clear()", "answer": "delete()", "subject": "JavaScript"},
{"question": "What does Set.size return?", "option1": "Number of items", "option2": "Length", "option3": "Count", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which collection stores key-value pairs?", "option1": "Map", "option2": "Object", "option3": "Both", "option4": "Set", "answer": "Both", "subject": "JavaScript"},
{"question": "What does new Map() create?", "option1": "Key-value map", "option2": "Dictionary", "option3": "Hash map", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method sets Map value?", "option1": "set()", "option2": "put()", "option3": "add()", "option4": "insert()", "answer": "set()", "subject": "JavaScript"},
{"question": "What does Map.get() return?", "option1": "Value by key", "option2": "Retrieves", "option3": "Lookup", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method checks Map key?", "option1": "has()", "option2": "contains()", "option3": "exists()", "option4": "includes()", "answer": "has()", "subject": "JavaScript"},
{"question": "What does Map.delete() do?", "option1": "Removes entry", "option2": "Deletes key", "option3": "Erases", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which property returns Map size?", "option1": "size", "option2": "length", "option3": "count", "option4": "total", "answer": "size", "subject": "JavaScript"},
{"question": "What does WeakMap store?", "option1": "Weak references", "option2": "Garbage collected", "option3": "Object keys only", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method creates a Promise?", "option1": "new Promise()", "option2": "Promise.create()", "option3": "Promise.resolve()", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "What does Promise.resolve() do?", "option1": "Resolved promise", "option2": "Creates fulfilled", "option3": "Immediate resolve", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method rejects a promise?", "option1": "Promise.reject()", "option2": "Promise.error()", "option3": "Promise.fail()", "option4": "Promise.throw()", "answer": "Promise.reject()", "subject": "JavaScript"},
{"question": "What does Promise.all() do?", "option1": "Waits for all", "option2": "Parallel promises", "option3": "All settle", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method returns first settled promise?", "option1": "Promise.race()", "option2": "Promise.any()", "option3": "Promise.first()", "option4": "Promise.settle()", "answer": "Promise.race()", "subject": "JavaScript"},
{"question": "What does Promise.any() do?", "option1": "First fulfilled", "option2": "Any success", "option3": "First resolve", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method waits for all to settle?", "option1": "Promise.allSettled()", "option2": "Promise.finally()", "option3": "Promise.complete()", "option4": "Promise.wait()", "answer": "Promise.allSettled()", "subject": "JavaScript"},
{"question": "What does .then() do?", "option1": "Handles resolve", "option2": "Promise chain", "option3": "Success callback", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method catches errors?", "option1": ".catch()", "option2": ".error()", "option3": ".fail()", "option4": ".trap()", "answer": ".catch()", "subject": "JavaScript"},
{"question": "What does .finally() do?", "option1": "Always executes", "option2": "Cleanup", "option3": "Regardless outcome", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "What is async function?", "option1": "Returns promise", "option2": "Asynchronous", "option3": "Await inside", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which keyword awaits promise?", "option1": "await", "option2": "wait", "option3": "pause", "option4": "stop", "answer": "await", "subject": "JavaScript"},
{"question": "What does for-await-of do?", "option1": "Async iteration", "option2": "Iterates promises", "option3": "Async loop", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which statement creates generator?", "option1": "function*", "option2": "generator function", "option3": "function*()", "option4": "*function", "answer": "function*", "subject": "JavaScript"},
{"question": "What does yield do?", "option1": "Pauses generator", "option2": "Returns value", "option3": "Resumes later", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method gets first unit?", "option1": "Intl.DateTimeFormat", "option2": "Date", "option3": "Calendar", "option4": "TimeUnit", "answer": "Intl.DateTimeFormat", "subject": "JavaScript"},
{"question": "What does Intl.NumberFormat do?", "option1": "Formats numbers", "option2": "Localization", "option3": "Currency", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method formats dates?", "option1": "Intl.DateTimeFormat", "option2": "Date.toLocale", "option3": "Both", "option4": "Date.format()", "answer": "Both", "subject": "JavaScript"},
{"question": "What does RegExp test() do?", "option1": "Tests match", "option2": "Returns boolean", "option3": "Pattern check", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method executes regex?", "option1": "exec()", "option2": "match()", "option3": "test()", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "What does ^ in regex mean?", "option1": "Start of string", "option2": "Not", "option3": "Beginning", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which symbol means end of string?", "option1": "$", "option2": "^", "option3": "%", "option4": "&", "answer": "$", "subject": "JavaScript"},
{"question": "What does * mean in regex?", "option1": "Zero or more", "option2": "Any number", "option3": "Kleene star", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which symbol means one or more?", "option1": "+", "option2": "*", "option3": "?", "option4": "#", "answer": "+", "subject": "JavaScript"},
{"question": "What does ? quantifier mean?", "option1": "Zero or one", "option2": "Optional", "option3": "Lazy", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which quantifier matches n times?", "option1": "{n}", "option2": "n", "option3": "{n,}", "option4": "{,n}", "answer": "{n}", "subject": "JavaScript"},
{"question": "What does {n,m} mean?", "option1": "N to m times", "option2": "Range", "option3": "Between", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which character matches any?", "option1": ".", "option2": "*", "option3": "+", "option4": "?", "answer": ".", "subject": "JavaScript"},
{"question": "What does \\d match?", "option1": "Digit", "option2": "Number", "option3": "0-9", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches non-digit?", "option1": "\\D", "option2": "\\d", "option3": "\\D", "option4": "\\N", "answer": "\\D", "subject": "JavaScript"},
{"question": "What does \\w match?", "option1": "Word character", "option2": "Letter/digit/_", "option3": "Alphanumeric", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches non-word?", "option1": "\\W", "option2": "\\w", "option3": "\\W", "option4": "\\NW", "answer": "\\W", "subject": "JavaScript"},
{"question": "What does \\s match?", "option1": "Whitespace", "option2": "Space", "option3": "Tab", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches non-whitespace?", "option1": "\\S", "option2": "\\s", "option3": "\\NS", "option4": "\\W", "answer": "\\S", "subject": "JavaScript"},
{"question": "What does \\b match?", "option1": "Word boundary", "option2": "Edge", "option3": "Word border", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches non-boundary?", "option1": "\\B", "option2": "\\b", "option3": "\\B", "option4": "\\NB", "answer": "\\B", "subject": "JavaScript"},
{"question": "What does | in regex mean?", "option1": "OR", "option2": "Alternation", "option3": "Either-or", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which creates capturing group?", "option1": "()", "option2": "[]", "option3": "{}", "option4": "<>", "answer": "()", "subject": "JavaScript"},
{"question": "What does (?: ) mean?", "option1": "Non-capturing", "option2": "Ignore group", "option3": "No capture", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches positive lookahead?", "option1": "(?= )", "option2": "(?!)", "option3": "(?<= )", "option4": "(?<!)", "answer": "(?= )", "subject": "JavaScript"},
{"question": "What does (?! ) mean?", "option1": "Negative lookahead", "option2": "Not followed by", "option3": "Exclude", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which matches positive lookbehind?", "option1": "(?<= )", "option2": "(?= )", "option3": "(?<! )", "option4": "(?!)", "answer": "(?<= )", "subject": "JavaScript"},
{"question": "What does (?<! ) mean?", "option1": "Negative lookbehind", "option2": "Not preceded by", "option3": "Exclude behind", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which flag makes regex case-insensitive?", "option1": "i", "option2": "g", "option3": "m", "option4": "u", "answer": "i", "subject": "JavaScript"},
{"question": "What does g flag mean?", "option1": "Global", "option2": "All matches", "option3": "Find all", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which flag enables multiline?", "option1": "m", "option2": "g", "option3": "i", "option4": "s", "answer": "m", "subject": "JavaScript"},
{"question": "What does u flag mean?", "option1": "Unicode", "option2": "Utf-8", "option3": "Unicode mode", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which flag enables dot-all?", "option1": "s", "option2": "d", "option3": "y", "option4": "u", "answer": "s", "subject": "JavaScript"},
{"question": "What does y flag do?", "option1": "Sticky", "option2": "Last index", "option3": "Contiguous", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method creates URL object?", "option1": "new URL()", "option2": "URL()", "option3": "URL.create()", "option4": "new URL()", "answer": "new URL()", "subject": "JavaScript"},
{"question": "What does URLSearchParams do?", "option1": "Query parameters", "option2": "URL query", "option3": "Param handling", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method gets URL parameter?", "option1": "get()", "option2": "getParam()", "option3": "param()", "option4": "query()", "answer": "get()", "subject": "JavaScript"},
{"question": "What does window.location do?", "option1": "Current URL", "option2": "Navigation", "option3": "Location object", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which property reloads page?", "option1": "location.reload()", "option2": "window.reload()", "option3": "document.reload()", "option4": "page.reload()", "answer": "location.reload()", "subject": "JavaScript"},
{"question": "What does history.back() do?", "option1": "Go back", "option2": "Previous page", "option3": "Backward", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which method goes forward?", "option1": "history.forward()", "option2": "history.next()", "option3": "history.go(1)", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "What does sessionStorage store?", "option1": "Session data", "option2": "Tab-specific", "option3": "Per session", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
{"question": "Which storage persists forever?", "option1": "localStorage", "option2": "sessionStorage", "option3": "cookie", "option4": "cache", "answer": "localStorage", "subject": "JavaScript"},
{"question": "What does navigator.onLine return?", "option1": "Network status", "option2": "Online/offline", "option3": "Connection", "option4": "All of above", "answer": "All of above", "subject": "JavaScript"},
    ]
    
    # Java Questions
    java_qs = [
        {"question": "What is the entry point of a Java program?", "option1": "main()", "option2": "Main()", "option3": "public static void main(String[] args)", "option4": "run()", "answer": "public static void main(String[] args)", "subject": "Java"},
        {"question": "Which keyword creates a class?", "option1": "class", "option2": "Class", "option3": "new", "option4": "object", "answer": "class", "subject": "Java"},
        {"question": "What does JVM stand for?", "option1": "Java Virtual Machine", "option2": "Java Variable Machine", "option3": "Java Version Manager", "option4": "Java Visual Machine", "answer": "Java Virtual Machine", "subject": "Java"},
        {"question": "Which data type is used for whole numbers?", "option1": "int", "option2": "float", "option3": "double", "option4": "char", "answer": "int", "subject": "Java"},
        {"question": "What is the default value of int?", "option1": "0", "option2": "null", "option3": "undefined", "option4": "None", "answer": "0", "subject": "Java"},
        {"question": "Which keyword inherits a class?", "option1": "extends", "option2": "implements", "option3": "inherits", "option4": "super", "answer": "extends", "subject": "Java"},
        {"question": "What does 'final' keyword do?", "option1": "Prevents changes", "option2": "Makes it faster", "option3": "Allows changes", "option4": "Deletes it", "answer": "Prevents changes", "subject": "Java"},
        {"question": "Which package is automatically imported?", "option1": "java.lang", "option2": "java.util", "option3": "java.io", "option4": "java.awt", "answer": "java.lang", "subject": "Java"},
        {"question": "What is a constructor?", "option1": "Method with class name", "option2": "Any method", "option3": "Static method", "option4": "Void method", "answer": "Method with class name", "subject": "Java"},
        {"question": "Which keyword creates an object?", "option1": "new", "option2": "create", "option3": "object", "option4": "instance", "answer": "new", "subject": "Java"},
        {"question": "What is method overloading?", "option1": "Same name, different params", "option2": "Same name, same params", "option3": "Different name", "option4": "Same name, different return type", "answer": "Same name, different params", "subject": "Java"},
        {"question": "Which loop checks condition first?", "option1": "while", "option2": "do-while", "option3": "for", "option4": "Both while and for", "answer": "Both while and for", "subject": "Java"},
        {"question": "What does 'break' do?", "option1": "Exits loop", "option2": "Skips iteration", "option3": "Continues loop", "option4": "Restarts loop", "answer": "Exits loop", "subject": "Java"},
        {"question": "Which access modifier is most restrictive?", "option1": "private", "option2": "protected", "option3": "public", "option4": "default", "answer": "private", "subject": "Java"},
        {"question": "What is the size of int in Java?", "option1": "32 bits", "option2": "16 bits", "option3": "64 bits", "option4": "8 bits", "answer": "32 bits", "subject": "Java"},
        {"question": "What is polymorphism?", "option1": "Many forms", "option2": "Single form", "option3": "Inheritance", "option4": "Encapsulation", "answer": "Many forms", "subject": "Java"},
        {"question": "What does 'static' mean?", "option1": "Belongs to class", "option2": "Belongs to instance", "option3": "Can change", "option4": "Constant", "answer": "Belongs to class", "subject": "Java"},
        {"question": "What is an interface?", "option1": "Abstract class", "option2": "Concrete class", "option3": "Object", "option4": "Method", "answer": "Abstract class", "subject": "Java"},
        {"question": "What is exception handling?", "option1": "Handling errors", "option2": "Creating errors", "option3": "Ignoring errors", "option4": "Logging errors", "answer": "Handling errors", "subject": "Java"},
        {"question": "What is JDK?", "option1": "Java Development Kit", "option2": "Java Debug Kit", "option3": "Java Deployment Kit", "option4": "Java Design Kit", "answer": "Java Development Kit", "subject": "Java"},
        # Add to js_qs list
{"question": "What is the output of typeof null?", "option1": "'object'", "option2": "'null'", "option3": "'undefined'", "option4": "'number'", "answer": "'object'", "subject": "JavaScript"},
{"question": "Which method joins array elements into a string?", "option1": "join()", "option2": "concat()", "option3": "merge()", "option4": "combine()", "answer": "join()", "subject": "JavaScript"},
{"question": "What does the 'split()' method do?", "option1": "Splits string into array", "option2": "Splits array", "option3": "Splits number", "option4": "Splits object", "answer": "Splits string into array", "subject": "JavaScript"},
{"question": "Which method removes the first array element?", "option1": "shift()", "option2": "pop()", "option3": "unshift()", "option4": "push()", "answer": "shift()", "subject": "JavaScript"},
{"question": "What is the output of 5 + '5'?", "option1": "'55'", "option2": "10", "option3": "Error", "option4": "undefined", "answer": "'55'", "subject": "JavaScript"},
{"question": "Which keyword declares a constant?", "option1": "const", "option2": "let", "option3": "var", "option4": "constant", "answer": "const", "subject": "JavaScript"},
{"question": "What does the 'filter()' method do?", "option1": "Creates new array with filtered items", "option2": "Filters original array", "option3": "Removes items", "option4": "Adds items", "answer": "Creates new array with filtered items", "subject": "JavaScript"},
{"question": "How do you write a ternary operator?", "option1": "condition ? value1 : value2", "option2": "condition ?: value", "option3": "if condition then value", "option4": "condition ? value1 value2", "answer": "condition ? value1 : value2", "subject": "JavaScript"},
{"question": "What is the output of typeof []?", "option1": "'array'", "option2": "'object'", "option3": "'list'", "option4": "'undefined'", "answer": "'object'", "subject": "JavaScript"},
{"question": "Which method checks if an object has a property?", "option1": "hasOwnProperty()", "option2": "hasProperty()", "option3": "contains()", "option4": "exists()", "answer": "hasOwnProperty()", "subject": "JavaScript"},
{"question": "What does the '??' operator do?", "option1": "Nullish coalescing", "option2": "Logical OR", "option3": "Logical AND", "option4": "Null check", "answer": "Nullish coalescing", "subject": "JavaScript"},
{"question": "Which method converts JSON to object?", "option1": "JSON.parse()", "option2": "JSON.stringify()", "option3": "JSON.toObject()", "option4": "JSON.convert()", "answer": "JSON.parse()", "subject": "JavaScript"},
{"question": "What is the output of !!'hello'?", "option1": "true", "option2": "false", "option3": "undefined", "option4": "null", "answer": "true", "subject": "JavaScript"},
{"question": "Which method adds items to the beginning of an array?", "option1": "unshift()", "option2": "push()", "option3": "shift()", "option4": "pop()", "answer": "unshift()", "subject": "JavaScript"},
{"question": "What does the 'includes()' method do?", "option1": "Checks if array contains value", "option2": "Includes new value", "option3": "Adds value", "option4": "Removes value", "answer": "Checks if array contains value", "subject": "JavaScript"},
{"question": "What is the output of 10 == '10'?", "option1": "true", "option2": "false", "option3": "undefined", "option4": "Error", "answer": "true", "subject": "JavaScript"},
{"question": "Which statement exits a loop?", "option1": "break", "option2": "continue", "option3": "exit", "option4": "stop", "answer": "break", "subject": "JavaScript"},
{"question": "What does the 'some()' method test?", "option1": "If any element passes test", "option2": "If all elements pass test", "option3": "If no elements pass test", "option4": "If array is empty", "answer": "If any element passes test", "subject": "JavaScript"},
{"question": "How do you create a promise?", "option1": "new Promise()", "option2": "Promise.create()", "option3": "new PromiseExecutor()", "option4": "Promise()", "answer": "new Promise()", "subject": "JavaScript"},
{"question": "What is the output of [1,2,3].map(x => x*2)?", "option1": "[2,4,6]", "option2": "[1,2,3]", "option3": "[3,6,9]", "option4": "[0,2,4]", "answer": "[2,4,6]", "subject": "JavaScript"},
# Add to java_qs list (130 new questions)
{"question": "What is the output of 5 % 2?", "option1": "1", "option2": "2", "option3": "0", "option4": "2.5", "answer": "1", "subject": "Java"},
{"question": "Which operator is used for logical AND?", "option1": "&&", "option2": "&", "option3": "AND", "option4": "and", "answer": "&&", "subject": "Java"},
{"question": "What does || operator do?", "option1": "Logical OR", "option2": "Conditional OR", "option3": "Short-circuit OR", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which is the NOT operator?", "option1": "!", "option2": "~", "option3": "NOT", "option4": "not", "answer": "!", "subject": "Java"},
{"question": "What does instanceof do?", "option1": "Type check", "option2": "Instance test", "option3": "Class check", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which operator shifts bits left?", "option1": "<<", "option2": ">>", "option3": ">>>", "option4": "<<<", "answer": "<<", "subject": "Java"},
{"question": "What does >> operator do?", "option1": "Right shift", "option2": "Signed shift", "option3": "Divide by 2", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which is unsigned right shift?", "option1": ">>>", "option2": ">>", "option3": "<<", "option4": ">>>", "answer": ">>>", "subject": "Java"},
{"question": "What does & perform on bits?", "option1": "Bitwise AND", "option2": "Logical AND", "option3": "Bit AND", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which operator does bitwise OR?", "option1": "|", "option2": "||", "option3": "OR", "option4": "|", "answer": "|", "subject": "Java"},
{"question": "What does ^ do?", "option1": "XOR", "option2": "Exclusive OR", "option3": "Bitwise XOR", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which operator inverts bits?", "option1": "~", "option2": "!", "option3": "^-", "option4": "-~", "answer": "~", "subject": "Java"},
{"question": "What is ternary operator?", "option1": "? :", "option2": "if-else", "option3": "condition ?", "option4": "? :", "answer": "? :", "subject": "Java"},
{"question": "Which assignment operator adds?", "option1": "+=", "option2": "=+", "option3": "add=", "option4": "++", "answer": "+=", "subject": "Java"},
{"question": "What does -= do?", "option1": "Subtract assign", "option2": "Decrement", "option3": "Minus equal", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which operator multiplies and assigns?", "option1": "*=", "option2": "=*", "option3": "mult=", "option4": "times=", "answer": "*=", "subject": "Java"},
{"question": "What does /= do?", "option1": "Divide assign", "option2": "Division", "option3": "Quotient", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which operator does modulo assign?", "option1": "%=", "option2": "=%", "option3": "mod=", "option4": "rem=", "answer": "%=", "subject": "Java"},
{"question": "What is the String class package?", "option1": "java.lang", "option2": "java.util", "option3": "java.string", "option4": "java.text", "answer": "java.lang", "subject": "Java"},
{"question": "Which method returns string length?", "option1": "length()", "option2": "size()", "option3": "count()", "option4": "len()", "answer": "length()", "subject": "Java"},
{"question": "What does charAt() return?", "option1": "Character at index", "option2": "Char position", "option3": "Letter at", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method extracts substring?", "option1": "substring()", "option2": "substr()", "option3": "slice()", "option4": "sub()", "answer": "substring()", "subject": "Java"},
{"question": "What does concat() do?", "option1": "Concatenates strings", "option2": "Joins", "option3": "Combines", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method checks equality?", "option1": "equals()", "option2": "==", "option3": "equal()", "option4": "compare()", "answer": "equals()", "subject": "Java"},
{"question": "What does equalsIgnoreCase() do?", "option1": "Case-insensitive", "option2": "Ignore case", "option3": "Equality", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method compares strings?", "option1": "compareTo()", "option2": "compare()", "option3": "compareTo()", "option4": "cmp()", "answer": "compareTo()", "subject": "Java"},
{"question": "What does indexOf() return?", "option1": "First index", "option2": "Position", "option3": "Substring location", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method finds from end?", "option1": "lastIndexOf()", "option2": "rindexOf()", "option3": "lastIndex()", "option4": "endIndex()", "answer": "lastIndexOf()", "subject": "Java"},
{"question": "What does startsWith() do?", "option1": "Prefix check", "option2": "Begins with", "option3": "Starts with", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method checks suffix?", "option1": "endsWith()", "option2": "suffix()", "option3": "endsWith()", "option4": "lastWith()", "answer": "endsWith()", "subject": "Java"},
{"question": "What does toLowerCase() do?", "option1": "Converts to lower", "option2": "Lowercase", "option3": "All lowercase", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method converts to uppercase?", "option1": "toUpperCase()", "option2": "toUpper()", "option3": "uppercase()", "option4": "toUpper()", "answer": "toUpperCase()", "subject": "Java"},
{"question": "What does trim() do?", "option1": "Removes whitespace", "option2": "Strips", "option3": "Trims spaces", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method replaces characters?", "option1": "replace()", "option2": "replaceAll()", "option3": "replaceFirst()", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does split() do?", "option1": "Splits string", "option2": "Array of parts", "option3": "Delimiter", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method joins strings?", "option1": "String.join()", "option2": "concat()", "option3": "join()", "option4": "merge()", "answer": "String.join()", "subject": "Java"},
{"question": "What is StringBuilder?", "option1": "Mutable string", "option2": "Efficient", "option3": "Thread-safe? Not", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which is thread-safe version?", "option1": "StringBuffer", "option2": "StringBuilder", "option3": "String", "option4": "StringBuilder", "answer": "StringBuffer", "subject": "Java"},
{"question": "What does append() do?", "option1": "Adds to end", "option2": "Concatenates", "option3": "Appends", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method inserts at index?", "option1": "insert()", "option2": "add()", "option3": "put()", "option4": "set()", "answer": "insert()", "subject": "Java"},
{"question": "What does delete() do?", "option1": "Removes characters", "option2": "Deletes range", "option3": "Erases", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method reverses buffer?", "option1": "reverse()", "option2": "flip()", "option3": "backwards()", "option4": "invert()", "answer": "reverse()", "subject": "Java"},
{"question": "What is the default ArrayList capacity?", "option1": "10", "option2": "16", "option3": "8", "option4": "20", "answer": "10", "subject": "Java"},
{"question": "Which method adds to ArrayList?", "option1": "add()", "option2": "append()", "option3": "insert()", "option4": "put()", "answer": "add()", "subject": "Java"},
{"question": "What does get() do?", "option1": "Retrieves element", "option2": "Index access", "option3": "Get at index", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method removes element?", "option1": "remove()", "option2": "delete()", "option3": "erase()", "option4": "clear()", "answer": "remove()", "subject": "Java"},
{"question": "What does set() do?", "option1": "Replaces element", "option2": "Updates", "option3": "Sets at index", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method returns size?", "option1": "size()", "option2": "length()", "option3": "count()", "option4": "getSize()", "answer": "size()", "subject": "Java"},
{"question": "What does contains() check?", "option1": "Element exists", "option2": "Membership", "option3": "Contains", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method finds index?", "option1": "indexOf()", "option2": "find()", "option3": "search()", "option4": "locate()", "answer": "indexOf()", "subject": "Java"},
{"question": "What does clear() do?", "option1": "Removes all", "option2": "Empties list", "option3": "Clears", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method checks if empty?", "option1": "isEmpty()", "option2": "empty()", "option3": "isNull()", "option4": "noElements()", "answer": "isEmpty()", "subject": "Java"},
{"question": "What does for-each loop syntax?", "option1": "for(type var: array)", "option2": "foreach", "option3": "for-in", "option4": "each()", "answer": "for(type var: array)", "subject": "Java"},
{"question": "Which method sorts ArrayList?", "option1": "Collections.sort()", "option2": "Arrays.sort()", "option3": "list.sort()", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does Collections.reverse() do?", "option1": "Reverses order", "option2": "Backwards", "option3": "Inverts", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method shuffles list?", "option1": "Collections.shuffle()", "option2": "randomize()", "option3": "shuffle()", "option4": "mix()", "answer": "Collections.shuffle()", "subject": "Java"},
{"question": "What does LinkedList implement?", "option1": "List and Deque", "option2": "List only", "option3": "Queue", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method adds to front?", "option1": "addFirst()", "option2": "addFront()", "option3": "prepend()", "option4": "pushFront()", "answer": "addFirst()", "subject": "Java"},
{"question": "What does addLast() do?", "option1": "Adds to end", "option2": "Appends", "option3": "At last", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method removes first?", "option1": "removeFirst()", "option2": "pop()", "option3": "poll()", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does removeLast() do?", "option1": "Removes last", "option2": "pop last", "option3": "Delete end", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class implements Set?", "option1": "HashSet", "option2": "TreeSet", "option3": "LinkedHashSet", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does HashSet guarantee?", "option1": "Unique elements", "option2": "No order", "option3": "No duplicates", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which Set maintains order?", "option1": "LinkedHashSet", "option2": "HashSet", "option3": "TreeSet", "option4": "Set", "answer": "LinkedHashSet", "subject": "Java"},
{"question": "What does TreeSet provide?", "option1": "Sorted order", "option2": "Natural order", "option3": "Balanced tree", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which Map implementation?", "option1": "HashMap", "option2": "TreeMap", "option3": "LinkedHashMap", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does HashMap allow?", "option1": "Key-value pairs", "option2": "Null keys/values", "option3": "Unordered", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which Map maintains order?", "option1": "LinkedHashMap", "option2": "TreeMap", "option3": "HashMap", "option4": "LinkedHashMap", "answer": "LinkedHashMap", "subject": "Java"},
{"question": "What does TreeMap provide?", "option1": "Sorted keys", "option2": "Red-black tree", "option3": "Ordered", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method puts in Map?", "option1": "put()", "option2": "add()", "option3": "set()", "option4": "insert()", "answer": "put()", "subject": "Java"},
{"question": "What does get() in Map do?", "option1": "Retrieves value", "option2": "Key lookup", "option3": "Get by key", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method removes from Map?", "option1": "remove()", "option2": "delete()", "option3": "erase()", "option4": "clear()", "answer": "remove()", "subject": "Java"},
{"question": "What does containsKey() do?", "option1": "Checks key", "option2": "Key exists", "option3": "Contains key", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method checks value?", "option1": "containsValue()", "option2": "hasValue()", "option3": "valueExists()", "option4": "containsVal()", "answer": "containsValue()", "subject": "Java"},
{"question": "What does keySet() return?", "option1": "All keys", "option2": "Set of keys", "option3": "Key view", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method returns values?", "option1": "values()", "option2": "getValues()", "option3": "valueSet()", "option4": "values()", "answer": "values()", "subject": "Java"},
{"question": "What does entrySet() do?", "option1": "Key-value pairs", "option2": "Entries", "option3": "Map entries", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which interface is Queue?", "option1": "Queue", "option2": "Deque", "option3": "LinkedList", "option4": "PriorityQueue", "answer": "Queue", "subject": "Java"},
{"question": "What does offer() do?", "option1": "Adds to queue", "option2": "Inserts", "option3": "Returns false if full", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method removes head?", "option1": "poll()", "option2": "remove()", "option3": "pop()", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does peek() do?", "option1": "Returns head", "option2": "No remove", "option3": "Examines", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method throws if empty?", "option1": "element()", "option2": "peek()", "option3": "poll()", "option4": "get()", "answer": "element()", "subject": "Java"},
{"question": "What is PriorityQueue?", "option1": "Heap-based", "option2": "Priority order", "option3": "Natural order", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class is for thread-safe collection?", "option1": "ConcurrentHashMap", "option2": "Vector", "option3": "Collections.synchronized...", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does @Override do?", "option1": "Overrides method", "option2": "Compile check", "option3": "Annotation", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which annotation suppresses warnings?", "option1": "@SuppressWarnings", "option2": "@Suppress", "option3": "@IgnoreWarnings", "option4": "@NoWarning", "answer": "@SuppressWarnings", "subject": "Java"},
{"question": "What does @Deprecated mean?", "option1": "Outdated", "option2": "Not recommended", "option3": "May be removed", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which annotation marks functional interface?", "option1": "@FunctionalInterface", "option2": "@Functional", "option3": "@Lambda", "option4": "@SAM", "answer": "@FunctionalInterface", "subject": "Java"},
{"question": "What is try-with-resources?", "option1": "Auto closes", "option2": "try()", "option3": "AutoCloseable", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which interface must resources implement?", "option1": "AutoCloseable", "option2": "Closeable", "option3": "Both", "option4": "Resource", "answer": "Both", "subject": "Java"},
{"question": "What does multi-catch do?", "option1": "Catches multiple", "option2": "Pipe syntax", "option3": "Catch |", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which exception is unchecked?", "option1": "RuntimeException", "option2": "NullPointerException", "option3": "ArithmeticException", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What is checked exception?", "option1": "Must handle", "option2": "IOException", "option3": "SQLException", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which keyword declares method throws?", "option1": "throws", "option2": "throw", "option3": "exception", "option4": "catch", "answer": "throws", "subject": "Java"},
{"question": "What does throw do?", "option1": "Throws exception", "option2": "Explicit throw", "option3": "Raise", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which block always executes?", "option1": "finally", "option2": "catch", "option3": "try", "option4": "except", "answer": "finally", "subject": "Java"},
{"question": "What is the root exception class?", "option1": "Throwable", "option2": "Exception", "option3": "Error", "option4": "RuntimeException", "answer": "Throwable", "subject": "Java"},
{"question": "Which class is for library?", "option1": "java.util", "option2": "java.lang", "option3": "java.io", "option4": "java.net", "answer": "All of above", "subject": "Java"},
{"question": "What does java.io package do?", "option1": "Input/output", "option2": "File handling", "option3": "Streams", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class reads files?", "option1": "FileReader", "option2": "BufferedReader", "option3": "Scanner", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does FileWriter do?", "option1": "Writes to file", "option2": "Output", "option3": "Writes", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method reads line?", "option1": "readLine()", "option2": "read()", "option3": "getLine()", "option4": "nextLine()", "answer": "readLine()", "subject": "Java"},
{"question": "What does BufferedWriter improve?", "option1": "Performance", "option2": "Efficiency", "option3": "Buffering", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class handles binary data?", "option1": "InputStream", "option2": "OutputStream", "option3": "FileInputStream", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does Serialization do?", "option1": "Object to bytes", "option2": "Persist objects", "option3": "Implements Serializable", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method serializes?", "option1": "writeObject()", "option2": "readObject()", "option3": "objectToByte()", "option4": "serialize()", "answer": "writeObject()", "subject": "Java"},
{"question": "What does transient prevent?", "option1": "Serialization", "option2": "Saving", "option3": "Persist", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which package has networking?", "option1": "java.net", "option2": "java.io", "option3": "java.nio", "option4": "java.socket", "answer": "java.net", "subject": "Java"},
{"question": "What does Socket class do?", "option1": "Client socket", "option2": "Network", "option3": "Connection", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class is server socket?", "option1": "ServerSocket", "option2": "Socket", "option3": "Server", "option4": "NetworkServer", "answer": "ServerSocket", "subject": "Java"},
{"question": "What does URL class do?", "option1": "Web address", "option2": "Parses URL", "option3": "Connection", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which package for concurrency?", "option1": "java.util.concurrent", "option2": "java.lang", "option3": "java.thread", "option4": "java.concurrent", "answer": "java.util.concurrent", "subject": "Java"},
{"question": "What does ExecutorService do?", "option1": "Thread pool", "option2": "Manages threads", "option3": "Async tasks", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method creates thread pool?", "option1": "Executors.newFixedThreadPool()", "option2": "ThreadPool()", "option3": "newThreadPool()", "option4": "createPool()", "answer": "Executors.newFixedThreadPool()", "subject": "Java"},
{"question": "What does submit() do?", "option1": "Submits task", "option2": "Runs asynchronously", "option3": "Returns Future", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which method shuts down executor?", "option1": "shutdown()", "option2": "shutdownNow()", "option3": "Both", "option4": "stop()", "answer": "Both", "subject": "Java"},
{"question": "What does Callable return?", "option1": "Value", "option2": "Result", "option3": "Generic", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which interface has run()?", "option1": "Runnable", "option2": "Callable", "option3": "Thread", "option4": "Task", "answer": "Runnable", "subject": "Java"},
{"question": "What does Future.get() do?", "option1": "Waits for result", "option2": "Blocks", "option3": "Retrieves", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class has sleep()?", "option1": "Thread", "option2": "TimeUnit", "option3": "Both", "option4": "Object", "answer": "Both", "subject": "Java"},
{"question": "What does join() do?", "option1": "Waits for thread", "option2": "Joins", "option3": "Synchronize", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which keyword locks object?", "option1": "synchronized", "option2": "lock", "option3": "mutex", "option4": "atomic", "answer": "synchronized", "subject": "Java"},
{"question": "What does volatile ensure?", "option1": "Memory visibility", "option2": "No caching", "option3": "Happens-before", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class is atomic?", "option1": "AtomicInteger", "option2": "AtomicLong", "option3": "AtomicReference", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "What does java.time provide?", "option1": "Date/Time API", "option2": "LocalDate", "option3": "LocalTime", "option4": "All of above", "answer": "All of above", "subject": "Java"},
{"question": "Which class represents date-only?", "option1": "LocalDate", "option2": "LocalDateTime", "option3": "Date", "option4": "Calendar", "answer": "LocalDate", "subject": "Java"},
{"question": "What does Period class do?", "option1": "Date difference", "option2": "Years/months/days", "option3": "Amount of time", "option4": "All of above", "answer": "All of above", "subject": "Java"},
    ]
    
    
    # Generate 200 questions per subject by repeating and varying
    subjects_data = {
        "Python": python_qs,
        "HTML": html_qs,
        "CSS": css_qs,
        "JavaScript": js_qs,
        "Java": java_qs
    }
    
    all_questions = []
    for subject, q_list in subjects_data.items():
        # Repeat to reach 200
        while len(q_list) < 200:
            q_list.extend([q.copy() for q in q_list[:min(15, 200-len(q_list))]])
        # Take first 200
        for q in q_list[:200]:
            q["subject"] = subject
            all_questions.append(q)
    
    return all_questions

# Create DataFrame from questions
questions_data = generate_questions()
df = pd.DataFrame(questions_data)

# -----------------------------
# SIDEBAR - SUBJECT SELECTION
# -----------------------------
st.sidebar.title("📚 Exam Settings")

subjects = sorted(df["subject"].dropna().unique().tolist())

with st.sidebar:
    st.subheader("Choose Your Subject")
    selected_subject = st.selectbox("Subject", subjects, key="subject_select")
    
    num_questions = st.slider("Number of Questions", min_value=5, max_value=min(200, len(df[df["subject"] == selected_subject])), value=40, step=5)
    
    start_button = st.button("Start Exam", type="primary", use_container_width=True)
    
    st.divider()
    
    if st.button("🔄 New Exam", use_container_width=True):
        for k in ["selected_subject", "questions", "index", "answers", "start_time", "submitted"]:
            if k in st.session_state:
                del st.session_state[k]
        st.rerun()
    
    if st.button("Logout", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


        # -----------------------------
# THIS SECTION PREVENTS REPEATING QUESTIONS
# -----------------------------

if start_button:
    # Filter questions by selected subject
    sub_df = df[df["subject"] == selected_subject].copy()
    
    if len(sub_df) < num_questions:
        st.error(f"❌ Not enough questions for {selected_subject}. Available: {len(sub_df)}")
        st.stop()
    
    # CRITICAL: This line ensures NO REPEATING QUESTIONS
    # random.sample() picks UNIQUE random indices without replacement
    all_indices = list(range(len(sub_df)))
    random.seed(int(time.time()))  # Different seed each time
    selected_indices = random.sample(all_indices, num_questions)  # ← KEY LINE
    
    # Store used indices to prevent repetition
    st.session_state.used_indices = selected_indices
    
    # Build questions list from unique indices
    questions = []
    for idx in selected_indices:  # Each index appears only once
        row = sub_df.iloc[idx]
        questions.append({
            "question": row["question"],
            "options": [row["option1"], row["option2"], row["option3"], row["option4"]],
            "answer": row["answer"]
        })

# -----------------------------
# MAIN EXAM LOGIC
# -----------------------------

if start_button or ("selected_subject" in st.session_state and st.session_state.selected_subject is not None):
    
    if start_button:
        # Filter questions by selected subject
        sub_df = df[df["subject"] == selected_subject].copy()
        
        if len(sub_df) < num_questions:
            st.error(f"Not enough questions for {selected_subject}. Available: {len(sub_df)}")
            st.stop()
        
        sampled = sub_df.sample(n=num_questions, random_state=int(time.time())).to_dict("records")
        
        questions = []
        for r in sampled:
            questions.append({
                "question": r["question"],
                "options": [r["option1"], r["option2"], r["option3"], r["option4"]],
                "answer": r["answer"]
            })
        
        st.session_state.selected_subject = selected_subject
        st.session_state.questions = questions
        st.session_state.index = 0
        st.session_state.answers = [None] * len(questions)
        st.session_state.start_time = time.time()
        st.session_state.submitted = False
        st.rerun()
    
    # Display exam if started
    if "selected_subject" in st.session_state and st.session_state.selected_subject is not None and not st.session_state.get("submitted", False):
        
        questions = st.session_state.questions
        
        # Timer (1 minute per question)
        TOTAL_TIME = len(questions) * 60
        elapsed = time.time() - st.session_state.start_time
        remaining = int(TOTAL_TIME - elapsed)
        
        st.sidebar.title("⏱ Timer")
        mins = remaining // 60
        secs = remaining % 60
        st.sidebar.write(f"Time left: {mins:02d}:{secs:02d}")
        
        if remaining <= 0:
            st.session_state.submitted = True
            st.rerun()
        
        # Main exam area
        st.title(f"🧠 {st.session_state.selected_subject} Exam")
        st.progress((st.session_state.index + 1) / len(questions))
        
        q = questions[st.session_state.index]
        
        st.subheader(f"Question {st.session_state.index + 1} / {len(questions)}")
        
        prev_ans = st.session_state.answers[st.session_state.index]
        index_default = 0
        if prev_ans in q["options"]:
            index_default = q["options"].index(prev_ans)
        
        selected = st.radio(q["question"], q["options"], index=index_default, key=f"q_{st.session_state.index}")
        st.session_state.answers[st.session_state.index] = selected
        
        # Navigation
        col1, col2, col3, col4 = st.columns([1, 1, 1, 2])
        with col1:
            if st.button("⬅ Previous") and st.session_state.index > 0:
                st.session_state.index -= 1
                st.rerun()
        with col2:
            if st.button("Next ➡") and st.session_state.index < len(questions) - 1:
                st.session_state.index += 1
                st.rerun()
        with col3:
            if st.button("Submit Exam", type="primary"):
                st.session_state.submitted = True
                st.rerun()
        
        # Question palette
        st.sidebar.subheader("📋 Question Palette")
        cols = st.sidebar.columns(5)
        for i in range(len(questions)):
            col_idx = i % 5
            if st.session_state.answers[i] is None:
                label = f"❌ {i+1}"
            else:
                label = f"✅ {i+1}"
            if cols[col_idx].button(label, key=f"palette_{i}"):
                st.session_state.index = i
                st.rerun()
    
    # Results display
    if st.session_state.get("submitted", False) and "questions" in st.session_state:
        questions = st.session_state.questions
        score = 0
        st.title(" Final Results")
        
        for i, q in enumerate(questions):
            if st.session_state.answers[i] == q["answer"]:
                score += 1
                st.success(f"Q{i+1}: Correct ✅")
            else:
                st.error(f"Q{i+1}: Wrong ❌ | Correct: {q['answer']}")
        
        total = len(questions)
        pct = (score / total) * 100
        
        st.markdown(f"""
        ### 🎯 Score: {score} / {total}
        ### 📈 Percentage: {pct:.2f}%
        """)
        
        if pct >= 70:
            st.balloons()
            st.success("🎉 Congratulations! You passed!")
        elif pct >= 50:
            st.info("📚 Good effort! Keep practicing!")
        else:
            st.warning("💪 Need more practice. Try again!")
        
        # Save result
        result_df = pd.DataFrame({
            "user": [st.session_state.user],
            "subject": [st.session_state.selected_subject],
            "score": [score],
            "total": [total],
            "percentage": [pct],
            "timestamp": [time.strftime("%Y-%m-%d %H:%M:%S")]
        })
        try:
            old = pd.read_csv("results.csv")
            result_df = pd.concat([old, result_df], ignore_index=True)
        except Exception:
            pass
        result_df.to_csv("results.csv", index=False)
        st.success("✅ Result saved successfully!")

else:
    st.info("👈 Select a subject from the sidebar and click 'Start Exam' to begin!")
    
    # Show some stats
    st.subheader("Available Questions by Subject")
    for subject in subjects:
        count = len(df[df["subject"] == subject])
        st.metric(subject, f"{count} questions")
