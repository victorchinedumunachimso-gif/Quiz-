import streamlit as st
import random

st.set_page_config(page_title='Quiz App', page_icon='⚡')

st.title('🧠 Online Quiz')

# -----------------------------
# QUIZ DATA (CATEGORIES)
# -----------------------------
quiz_data = {

    "Science": [
        {'question': 'Who created the light bulb?',
         'options': ['Marie Curie', 'Thomas Edison', 'Albert Einstein', 'Michael Jackson'],
         'answer': 'Thomas Edison'},

        {'question': 'Who is the father of Modern Physics?',
         'options': ['Isaac Newton', 'Benjamin Franklyn', 'Robert Hooke', 'Galileo Galelei'],
         'answer': 'Galileo Galelei'},

        {'question': 'Most abundant element in universe?',
         'options': ['Oxygen', 'Hydrogen', 'Aluminium', 'Nitrogen'],
         'answer': 'Hydrogen'},

        {'question': 'Percentage of water on Earth?',
         'options': ['50%', '20%', '75%', '100%'],
         'answer': '75%'},

        {'question': 'Nitrogen percentage in air?',
         'options': ['39%', '28%', '54%', '78%'],
         'answer': '78%'},

        {'question': 'Fastest thing?',
         'options': ['Sound', 'Light', 'Car', 'Water'],
         'answer': 'Light'},

        {'question': 'Formula for water?',
         'options': ['H2O', 'H2SO4', 'NO2', 'NaCl'],
         'answer': 'H2O'},

        {'question': 'Earth twin?',
         'options': ['Mars', 'Venus', 'Jupiter', 'Saturn'],
         'answer': 'Venus'},

        {'question': 'Gravity on Earth?',
         'options': ['20m/s²', '19m/s²', '9.8m/s²', '13m/s²'],
         'answer': '9.8m/s²'},

        {'question': 'Who created Newton laws?',
         'options': ['Albert Einstein', 'Isaac Newton', 'Lavoiser', 'Marie Curie'],
         'answer': 'Isaac Newton'},
    ],

    "Current Affairs": [
        {"question": "UN Secretary-General (2026)?",
         "options": ["Ban Ki-moon", "António Guterres", "Joe Biden", "Macron"],
         "answer": "António Guterres"},

        {"question": "FIFA 2022 host?",
         "options": ["USA", "Qatar", "Brazil", "Russia"],
         "answer": "Qatar"},

        {"question": "Largest population in Africa?",
         "options": ["Kenya", "Nigeria", "South Africa", "Egypt"],
         "answer": "Nigeria"},

        {"question": "Tech company behind iPhone?",
         "options": ["Samsung", "Google", "Apple", "Microsoft"],
         "answer": "Apple"},

        {"question": "BRICS 2024 member?",
         "options": ["Nigeria", "Saudi Arabia", "Germany", "Japan"],
         "answer": "Saudi Arabia"},

        {"question": "Capital of UK?",
         "options": ["London", "Paris", "Berlin", "Rome"],
         "answer": "London"},

        {"question": "Nigeria independence year?",
         "options": ["1960", "1970", "1980", "1950"],
         "answer": "1960"},

        {"question": "Currency of Nigeria?",
         "options": ["Naira", "Dollar", "Cedi", "Rand"],
         "answer": "Naira"},

        {"question": "Continent with most countries?",
         "options": ["Africa", "Asia", "Europe", "America"],
         "answer": "Africa"},

        {"question": "Gold symbol?",
         "options": ["Au", "Ag", "Fe", "Pb"],
         "answer": "Au"},
    ],

    "ICT": [
        {"question": "CPU stands for?",
         "options": ["Central Processing Unit", "Control Unit", "Computer Unit", "Central Power"],
         "answer": "Central Processing Unit"},

        {"question": "RAM means?",
         "options": ["Random Access Memory", "Read Memory", "Run Memory", "Real Memory"],
         "answer": "Random Access Memory"},

        {"question": "Brain of computer?",
         "options": ["CPU", "RAM", "Monitor", "Keyboard"],
         "answer": "CPU"},

        {"question": "HTML is used for?",
         "options": ["Web pages", "Games", "AI", "Robotics"],
         "answer": "Web pages"},

        {"question": "Python is a?",
         "options": ["Programming Language", "Browser", "OS", "Game"],
         "answer": "Programming Language"},

        {"question": "Storage device?",
         "options": ["Hard Drive", "Mouse", "Monitor", "Speaker"],
         "answer": "Hard Drive"},

        {"question": "Input device?",
         "options": ["Keyboard", "Monitor", "Printer", "Speaker"],
         "answer": "Keyboard"},

        {"question": "Output device?",
         "options": ["Monitor", "Keyboard", "Mouse", "Scanner"],
         "answer": "Monitor"},

        {"question": "OS example?",
         "options": ["Windows", "Word", "Excel", "Chrome"],
         "answer": "Windows"},

        {"question": "Internet is?",
         "options": ["Network", "Device", "App", "Game"],
         "answer": "Network"},
    ]
}

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📚 Categories")

category = st.sidebar.selectbox("Choose a category", list(quiz_data.keys()))

# Shuffle
if st.sidebar.button("🔄 Shuffle Questions"):
    random.shuffle(quiz_data[category])

questions = quiz_data[category]

# -----------------------------
# QUIZ DISPLAY
# -----------------------------
st.subheader(f"Category: {category}")

user_answers = []

for i, q in enumerate(questions):
    st.progress((i + 1) / len(questions))  # progress bar

    # ans = st.radio(
    #     f"{i+1}. {q['question']}",
    #    [None] + q["options"],
    #    format_func = lambda x:"Select an answer..." if x is None else x,
    #     key=f"{category}_{i}",
    #     index=0
    # )


    ans = st.radio(
    f"{i+1}. {q['question']}",
    [None] + q["options"],  # Add None as first option
    format_func=lambda x: 'Select an answer...' if x is None else x,
    key=f"{category}_{i}",
    index=0 # Default to None option
)
    user_answers.append(ans)

# -----------------------------
# SUBMIT
# -----------------------------
if st.button("✅ Submit Quiz"):
    score = 0

    st.subheader("📊 Results")

    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            score += 1
            st.success(f"Q{i+1}: Correct ✅")
        else:
            st.error(f"Q{i+1}: Wrong ❌ | Correct: {q['answer']}")

    st.write(f"### 🎯 Score: {score} / {len(questions)}")

    if score == len(questions):
        st.balloons()
        st.success("🔥 Perfect Score!")
    elif score >= 7:
        st.info("👏 Very Good!")
    elif score >= 5:
        st.warning("👍 Good effort!")
    else:
        st.error("📚 Keep practicing!")




