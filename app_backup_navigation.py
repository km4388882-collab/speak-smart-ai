from backend.progress import record_practice, get_progress
import streamlit as st
import html

from backend.grammar import correct_grammar, validate_sentence
from backend.interview import get_interview_questions, evaluate_answer
from backend.vocabulary import get_daily_words, get_vocabulary_quiz
# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Speak Smart AI",
    page_icon="🎤",
    layout="wide"
)


# ==========================================
# CUSTOM DESIGN - AURORA AI THEME
# ==========================================

st.markdown("""
<style>
/* Vocabulary quiz option visibility */
[data-testid="stRadio"] label,
[data-testid="stRadio"] label p,
[data-testid="stRadio"] label span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Radio button question labels */
[data-testid="stRadio"] > label {
    color: #FFFFFF !important;
}

/* Radio button hover effect */
[data-testid="stRadio"] label:hover {
    color: #00E5FF !important;
}
/* Vocabulary expander visibility fix */

div[data-testid="stExpander"] details summary {
    background-color: #F4F0FF !important;
    color: #25203D !important;
    border: 1px solid #A78BFA !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] details summary p {
    color: #25203D !important;
    font-weight: 700 !important;
}

div[data-testid="stExpander"] details summary svg {
    fill: #25203D !important;
    color: #25203D !important;
}

div[data-testid="stExpander"] details[open] summary {
    background-color: #D9F0FF !important;
    color: #25203D !important;
}

div[data-testid="stExpander"] details[open] {
    border: 1px solid #A78BFA !important;
    border-radius: 10px !important;
}

/* Main background */
.stApp {
    background: linear-gradient(
        135deg,
        #17152F,
        #29204D,
        #173B50
    );
    color: #FFFFFF;
}

/* Main content width */
.block-container {
    max-width: 1050px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

/* General text */
.stMarkdown p,
.stMarkdown li {
    color: #F4F0FF !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #F4F0FF !important;
    color: #25203D !important;
    -webkit-text-fill-color: #25203D !important;
    border: 2px solid #A78BFA !important;
    border-radius: 12px !important;
    font-weight: 500 !important;
}

/* Placeholder */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #77758D !important;
    -webkit-text-fill-color: #77758D !important;
    opacity: 1 !important;
}

/* Input labels */
.stTextInput label,
.stTextArea label {
    color: #FFFFFF !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #9B5DE5,
        #F15BB5,
        #00BBF9
    );
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px;
    font-weight: bold;
    padding: 12px 24px;
}

/* Button hover */
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px #F15BB555;
}

/* Alert text visibility */
[data-testid="stAlert"] p {
    color: #25203D !important;
    font-weight: 600 !important;
}

/* Divider */
hr {
    border-color: #8175B5;
}

/* Footer */
footer {
    visibility: hidden;
}
/* Submit Quiz button visibility */
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        90deg,
        #9B5DE5,
        #F15BB5,
        #00BBF9
    ) !important;

    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;

    font-weight: 700 !important;
    font-size: 16px !important;

    border: none !important;
    border-radius: 12px !important;

    padding: 12px 24px !important;
}

/* Submit button text */
[data-testid="stFormSubmitButton"] button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Fix Learning Progress text visibility */

h1, h2, h3, h4, p, label {
    color: #ffffff !important;
}

/* Streamlit metric labels */
[data-testid="stMetricLabel"] {
    color: #ffffff !important;
}

[data-testid="stMetricLabel"] p {
    color: #ffffff !important;
}

/* Metric numbers */
[data-testid="stMetricValue"] {
    color: #22d3ee !important;
}

/* Buttons */
.stButton button {
    color: #ffffff !important;
    font-weight: bold !important;
}

/* Radio button text */
[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #ffffff !important;
}

/* General text visibility */
.stMarkdown, .stMarkdown p {
    color: #ffffff !important;
}
/* SIDEBAR DESIGN AND TEXT VISIBILITY */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #17152F,
        #29204D,
        #173B50
    ) !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    color: #00E5FF !important;
}
/* SIDEBAR NAVIGATION SPACING */

[data-testid="stSidebar"] [data-testid="stRadio"] {
    gap: 12px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding-top: 8px !important;
    padding-bottom: 8px !important;
    margin-bottom: 6px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    margin-bottom: 18px !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🎤 Speak Smart AI")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "✍️ Grammar Practice",
        "💼 HR Interview",
        "🎤 AI Interview",
        "🧠 Vocabulary Quiz",
        "🏆 Learning Progress"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Learn • Practice • Improve")
# ==========================================
# MODERN APPLICATION DASHBOARD
# ==========================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #312E81, #6D28D9, #0E7490);
    padding: 35px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 25px;
">
    <h1 style="color:white; font-size:42px;">
        🎤 Speak Smart AI
    </h1>
    <h3 style="color:#E0F2FE;">
        Your Personal English Speaking Coach
    </h3>
    <p style="color:white; font-size:17px;">
        Learn English • Improve Grammar • Build Confidence
    </p>
</div>
""", unsafe_allow_html=True)

st.info(
    "🌟 Welcome to Speak Smart AI! "
    "Practice every day and improve your communication skills."
)

# ==========================================
# USER NAME
# ==========================================

name = st.text_input(
    "Enter your name",
    placeholder="Enter your name here..."
)

if name.strip():

    safe_name = html.escape(name.strip())

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(
                90deg,
                #DDF8EF,
                #D9F0FF
            );
            color: #174C48;
            padding: 18px;
            border-radius: 12px;
            font-size: 20px;
            font-weight: 700;
            border-left: 5px solid #28D7C5;
            margin: 15px 0;
        ">
            👋 Welcome, {safe_name}!
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# SENTENCE INPUT
# ==========================================

sentence = st.text_area(
    "Write an English sentence here:",
    height=150,
    placeholder="Example: I am learning English."
)


# ==========================================
# START LEARNING
# ==========================================

if st.button("🚀 Start Learning"):

    if not name.strip():

        st.warning("Please enter your name.")

    elif not sentence.strip():

        st.warning("Please enter an English sentence.")

    else:

        is_valid, result = validate_sentence(sentence)

        if is_valid:
            record_practice(name, activity="interview")

            st.success(
                "Your sentence passed basic validation!"
            )

            st.write("Your practice sentence:")
            st.info(result)

            # AI Grammar Correction
            st.subheader("✨ AI Grammar Correction")

            corrections = correct_grammar(result)

            if corrections is None:

                st.error(
                    "Grammar checking service is unavailable."
                )

            elif corrections:

                st.warning("Grammar mistakes found!")

                corrected_sentence = result

                # Apply corrections from right to left
                for item in sorted(
                    corrections,
                    key=lambda x: x["offset"],
                    reverse=True
                ):

                    start = item["offset"]
                    end = start + item["length"]

                    corrected_sentence = (
                        corrected_sentence[:start]
                        + item["suggestion"]
                        + corrected_sentence[end:]
                    )

                st.write("Original sentence:")
                st.info(result)

                st.write("Corrected sentence:")
                st.success(corrected_sentence)

                st.write("Explanation:")

                for item in corrections:

                    st.write(
                        "•", item["message"]
                    )

            else:

                st.success(
                    "Excellent! No grammar mistakes found."
                )

        else:

            st.error(result)


# ==========================================
# HR INTERVIEW PRACTICE
# ==========================================

st.divider()

st.header("💼 HR Interview Practice")

st.write(
    "Practice common HR interview questions "
    "and improve your communication skills."
)

# Get interview questions
questions = get_interview_questions()

# Select interview question
selected_question = st.selectbox(
    "Choose an interview question:",
    questions,
    key="interview_question"
)

# Display selected question
st.info(f"🎯 Your Question: {selected_question}")

# Student answer
answer = st.text_area(
    "Type your interview answer here:",
    placeholder="Start writing your answer...",
    height=150,
    key="interview_answer"
)

# Submit answer
if st.button("Submit My Answer", key="submit_interview"):

    if not answer.strip():
        st.warning("Please enter your answer first.")

    else:
        word_count = len(answer.split())

        st.success("Your answer has been submitted!")

        st.write("### Your Answer")
        st.write(answer)

        st.write(f"📝 Word Count: {word_count}")

        st.info(
            "Next, we will add AI-based answer evaluation "
            "and communication scoring."
        )

# ==========================================
# AI INTERVIEW PRACTICE
# ==========================================

st.divider()

st.header("🎤 AI Interview Practice")

st.write("Practice your interview skills and receive instant feedback.")

questions = get_interview_questions()

selected_question = st.selectbox(
    "Choose an interview question:",
    questions
)

answer = st.text_area(
    "Write your answer here:",
    placeholder="Type your interview answer...",
    height=150
)


if st.button("Evaluate My Answer", key="evaluate_interview"):

    if answer.strip():
        record_practice(name)

        result = evaluate_answer(answer)

        st.success("Your answer has been evaluated!")

        st.subheader("📊 Your Interview Score")

        st.markdown("""
        <style>
        /* Streak dashboard visibility */

[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #00E5FF !important;
    font-size: 35px !important;
    font-weight: bold !important;
}
        [data-testid="stMetricLabel"] {
            color: white !important;
        }

        [data-testid="stMetricValue"] {
            color: #00E5FF !important;
            font-size: 45px !important;
            font-weight: bold !important;
        }
        </style>
        """, unsafe_allow_html=True)

        st.metric(
            "Total Score",
            f"{result['total_score']}/100"
        )

        st.write("### Score Breakdown")

        st.write(f"Grammar: {result['grammar']}/25")
        st.write(f"Vocabulary: {result['vocabulary']}/15")
        st.write(f"Structure: {result['structure']}/20")
        st.write(f"Clarity: {result['clarity']}/15")
        st.write(f"Completeness: {result['completeness']}/25")

        # Detailed Interview Feedback

        st.divider()

        st.subheader("🌟 Your Strengths")

        for item in result["strengths"]:
            st.success("✓ " + item)

        st.subheader("📌 Areas to Improve")

        for item in result["improvements"]:
            st.warning(item)

        st.subheader("💡 Suggestions")

        for item in result["suggestions"]:
            st.info(item)

        st.caption(
            f"Total words in your answer: {result['word_count']}"
        )


    else:
        st.warning("Please enter your answer first.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "🎤 Speak Smart AI | Your Personal English Learning Assistant"
)

# ==========================================
# INTERACTIVE VOCABULARY QUIZ
# ==========================================

st.divider()

st.header("🧠 Interactive Vocabulary Quiz")

st.write("Test your English vocabulary knowledge!")

# Initialize session state
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0

if "quiz_xp" not in st.session_state:
    st.session_state.quiz_xp = 0

# Start Quiz
if st.button("🚀 Start Vocabulary Quiz"):

    st.session_state.quiz_questions = get_vocabulary_quiz()
    st.session_state.quiz_submitted = False
    st.session_state.quiz_score = 0
    st.session_state.quiz_xp = 0

    # Clear previous answers
    for i in range(5):
        st.session_state.pop(f"quiz_{i}", None)

    st.rerun()

# Display Questions
if st.session_state.quiz_questions:

    total_questions = len(st.session_state.quiz_questions)

    st.info(f"Total Questions: {total_questions}")

    answers = []

    with st.form("vocabulary_quiz_form"):

        for i, question in enumerate(
            st.session_state.quiz_questions
        ):

            st.subheader(f"Question {i + 1}")

            st.write(question["question"])

            selected = st.radio(
                "Choose your answer:",
                question["options"],
                key=f"quiz_{i}"
            )

            answers.append(selected)

        submitted = st.form_submit_button(
            "Submit Quiz"
        )

    # Calculate Score
    if submitted:

        score = 0

        for i, question in enumerate(
            st.session_state.quiz_questions
        ):

            if answers[i] == question["answer"]:
                score += 1

        st.session_state.quiz_submitted = True
        st.session_state.quiz_score = score

        # Award XP
        st.session_state.quiz_xp = score * 10

    # Display Results
    if st.session_state.quiz_submitted:

        score = st.session_state.quiz_score

        percentage = (score / total_questions) * 100

        st.divider()

        st.subheader("🏆 Your Quiz Results")

        st.metric(
            "Your Score",
            f"{score}/{total_questions}"
        )

        st.metric(
            "Percentage",
            f"{percentage:.0f}%"
        )

        st.metric(
            "XP Earned",
            f"+{st.session_state.quiz_xp} ⭐"
        )

        st.progress(percentage / 100)

        st.subheader("📝 Answer Review")

        for i, question in enumerate(
            st.session_state.quiz_questions
        ):

            st.write(f"**Question {i + 1}: {question['question']}**")

            if st.session_state[f"quiz_{i}"] == question["answer"]:

                st.success("✅ Correct answer!")

            else:

                st.error(
                    f"❌ Correct answer: {question['answer']}"
                )

            st.info(question["explanation"])

        # Performance Feedback
        if score == total_questions:

            st.balloons()
            st.success("🌟 Excellent! Perfect score!")

        elif percentage >= 60:

            st.success("👏 Good job! Keep practising.")

        else:

            st.warning(
                "📚 Keep learning. Practice makes you better!"
            )

        st.info(
            "💡 Tip: Review the explanations and "
            "practise these words in daily conversations."
        )

# ==========================================
# XP POINTS AND ACHIEVEMENT DASHBOARD
# ==========================================

st.divider()
st.header("🔥 Your Learning Progress")

if name.strip():

    progress = get_progress(name)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Current Streak 🔥",
        progress["current_streak"]
    )

    col2.metric(
        "Longest Streak 🏆",
        progress["longest_streak"]
    )

    col3.metric(
        "Practice Days 📅",
        progress["total_days"]
    )

    col4.metric(
        "Total XP ⭐",
        progress["xp"]
    )

    st.subheader("🏅 Your Achievement Badges")

    if progress["badges"]:

        for badge in progress["badges"]:
            st.success(f"🏆 {badge}")

    else:
        st.info("Complete your first practice to unlock a badge!")

    st.info(
        "Keep practising daily to earn more XP and unlock badges!"
    )

else:
    st.info("Enter your name to view your learning progress.")
