import html
import streamlit as st

from backend.progress import record_practice, get_progress
from backend.grammar import correct_grammar, validate_sentence
from backend.interview import get_interview_questions, evaluate_answer
from backend.vocabulary import get_vocabulary_quiz
from backend.voice import transcribe_audio, translate_text, generate_speech


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Speak Smart AI",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================
# 2. THEME
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #17152F, #29204D, #173B50);
        color: #FFFFFF;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4 {
        color: #FFFFFF !important;
        font-weight: 750 !important;
    }

    p, li, label, [data-testid="stMarkdownContainer"] {
        color: #F4F0FF;
    }

    .stTextInput input,
    .stTextArea textarea {
        background: #F4F0FF !important;
        color: #25203D !important;
        -webkit-text-fill-color: #25203D !important;
        border: 2px solid #A78BFA !important;
        border-radius: 12px !important;
    }

    .stTextInput label,
    .stTextArea label,
    .stSelectbox label,
    [data-testid="stRadio"] label,
    [data-testid="stRadio"] p {
        color: #FFFFFF !important;
    }

    .stButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(90deg, #9B5DE5, #F15BB5, #00BBF9) !important;
        color: #FFFFFF !important;
        border: 0 !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 10px 22px !important;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        box-shadow: 0 5px 20px #F15BB555;
        transform: translateY(-1px);
    }

    /* Keep every button label readable, including form submit buttons. */
    .stFormSubmitButton > button,
    .stButton > button {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #17152F, #29204D, #173B50) !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #FFFFFF !important;
    }

    [data-testid="stMetricValue"] {
        color: #00E5FF !important;
        font-weight: 750 !important;
    }

    [data-testid="stAlert"] p {
        color: #25203D !important;
        font-weight: 600 !important;
    }

    [data-testid="stExpander"] summary {
        background: #F4F0FF !important;
        border-radius: 10px !important;
    }

    [data-testid="stExpander"] summary p {
        color: #25203D !important;
        font-weight: 700 !important;
    }

    hr {
        border-color: #8175B5;
    }

    footer {
        visibility: hidden;
    }

    #MainMenu {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =====================================================
# 3. REUSABLE HEADER AND FOOTER
# =====================================================

def show_header(title: str, subtitle: str) -> None:
    safe_title = html.escape(str(title))
    safe_subtitle = html.escape(str(subtitle))

    header_html = f"""
    <div style="
        background: linear-gradient(120deg, #312E81, #6D28D9, #0E7490);
        padding: 28px 22px;
        border-radius: 18px;
        text-align: center;
        font-family: Arial, sans-serif;
        margin-bottom: 22px;
    ">
        <h1 style="
            color: #FFFFFF;
            font-size: 32px;
            margin: 0 0 10px 0;
        ">{safe_title}</h1>
        <p style="
            color: #E0F2FE;
            font-size: 16px;
            margin: 0;
        ">{safe_subtitle}</p>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)


def show_footer() -> None:
    footer_html = """
    <div style="
        background: linear-gradient(120deg, #312E81, #6D28D9, #0E7490);
        text-align: center;
        padding: 22px 15px;
        border-radius: 15px;
        margin-top: 35px;
        width: 100%;
        box-sizing: border-box;
        font-family: Arial, sans-serif;
    ">
        <h3 style="
            color: #FFFFFF;
            font-size: 23px;
            margin: 0 0 8px 0;
        ">🎤 Speak Smart AI</h3>
        <p style="color: #E0F2FE; margin: 5px 0;">
            Your Personal English Learning Assistant
        </p>
        <p style="color: #E0F2FE; font-size: 13px; margin: 5px 0;">
            Learn • Practice • Improve • Succeed
        </p>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)


# =====================================================
# 4. SESSION STATE
# =====================================================

DEFAULTS = {
    "user_name": "",
    "quiz_questions": [],
    "quiz_submitted": False,
    "quiz_score": 0,
    "quiz_xp": 0,
    "quiz_run_id": 0,
}

for key, default_value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = default_value

if "profile_name" not in st.session_state:
    st.session_state.profile_name = st.session_state.user_name


# =====================================================
# 5. SIDEBAR
# =====================================================

st.sidebar.title("🎤 Speak Smart AI")
st.sidebar.markdown("---")
st.sidebar.subheader("👤 Your Profile")

entered_name = st.sidebar.text_input(
    "Enter your name",
    placeholder="Your name",
    key="profile_name",
)

st.session_state.user_name = entered_name.strip()

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "✍️ Grammar Practice",
        "💼 HR Interview",
        "🎤 AI Interview",
        "🧠 Vocabulary Quiz",
        "🏆 Learning Progress",
        "🎙️ Voice Assistant",
    ],
    key="main_navigation",
)

st.sidebar.markdown("---")
st.sidebar.caption("Learn • Practice • Improve")

name = st.session_state.user_name


# =====================================================
# 6. HOME
# =====================================================

if page == "🏠 Home":
    show_header(
        "🎤 Speak Smart AI",
        "Your Personal English Speaking Coach",
    )

    st.info(
        "🌟 Welcome to Speak Smart AI! Practice every day "
        "and improve your English communication skills."
    )

    if name:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(90deg, #DDF8EF, #D9F0FF);
                color: #174C48;
                padding: 18px;
                border-radius: 12px;
                font-size: 19px;
                font-weight: 700;
                margin: 15px 0;
            ">
                👋 Welcome back, {html.escape(name)}!
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.warning("Please enter your name in the sidebar to get started.")

    st.subheader("🚀 Your Learning Dashboard")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            ### ✍️ Grammar Practice
            - Write English sentences.
            - Check sentence validity.
            - Find grammar mistakes.
            - Get corrected sentences.
            """
        )

    with col2:
        st.markdown(
            """
            ### 💼 HR Interview
            - Practise common HR questions.
            - Improve answer writing.
            - Check your answer length.
            - Build interview confidence.
            """
        )

    col3, col4 = st.columns(2)
    with col3:
        st.markdown(
            """
            ### 🎤 AI Interview
            - Answer interview questions.
            - Receive an evaluation score.
            - Get feedback out of 100.
            - Understand areas to improve.
            """
        )

    with col4:
        st.markdown(
            """
            ### 🧠 Vocabulary Quiz
            - Practise English vocabulary.
            - Answer multiple-choice questions.
            - Earn XP points.
            - Review correct answers.
            """
        )

    st.divider()
    st.subheader("🎯 Start Your Learning Journey")
    st.write("Select a learning section from the sidebar and start practising today!")

    if name:
        st.success(f"Keep going, {name}! Consistency is the key to improvement.")


# =====================================================
# 7. GRAMMAR PRACTICE
# =====================================================

elif page == "✍️ Grammar Practice":
    show_header(
        "✍️ Grammar Practice",
        "Improve your English grammar with AI assistance",
    )

    st.write(
        "Write an English sentence below. The grammar checker "
        "will help identify possible mistakes."
    )

    sentence = st.text_area(
        "Write your English sentence:",
        height=150,
        placeholder="Example: I am learning English.",
        key="grammar_sentence",
    )

    if st.button("✨ Check My Grammar", key="grammar_check"):
        if not name:
            st.warning("Please enter your name in the sidebar.")
        elif not sentence.strip():
            st.warning("Please enter a sentence first.")
        else:
            try:
                with st.spinner("Checking your sentence..."):
                    is_valid, result = validate_sentence(sentence.strip())

                    if not is_valid:
                        st.error(str(result))
                    else:
                        original_sentence = str(result)
                        st.success("Your sentence passed basic validation!")
                        st.subheader("📝 Original Sentence")
                        st.info(original_sentence)

                        corrections = correct_grammar(original_sentence)

                        if corrections is None:
                            st.error(
                                "The grammar service is unavailable. "
                                "Check your internet connection and try again."
                            )
                        elif not corrections:
                            st.success("🌟 Excellent! No grammar mistakes found.")
                        else:
                            corrected_sentence = original_sentence

                            # Apply edits from right to left so offsets remain valid.
                            for item in sorted(
                                corrections,
                                key=lambda correction: int(correction.get("offset", 0)),
                                reverse=True,
                            ):
                                try:
                                    start = int(item.get("offset", 0))
                                    length = int(item.get("length", 0))
                                    replacements = item.get("replacements", [])

                                    # Support both common backend result formats.
                                    suggestion = item.get("suggestion")
                                    if not suggestion and replacements:
                                        first_replacement = replacements[0]
                                        if isinstance(first_replacement, dict):
                                            suggestion = first_replacement.get("value", "")
                                        else:
                                            suggestion = str(first_replacement)

                                    suggestion = str(suggestion or "")
                                    end = start + length

                                    if 0 <= start <= end <= len(corrected_sentence):
                                        corrected_sentence = (
                                            corrected_sentence[:start]
                                            + suggestion
                                            + corrected_sentence[end:]
                                        )
                                except (TypeError, ValueError, IndexError):
                                    continue

                            st.subheader("✨ Corrected Sentence")
                            st.success(corrected_sentence)

                            st.subheader("📌 Grammar Explanations")
                            for item in corrections:
                                message = item.get(
                                    "message",
                                    "Grammar correction suggested.",
                                )
                                st.write(f"• {message}")

                                mistake = item.get("mistake")
                                suggestion = item.get("suggestion")
                                if mistake:
                                    st.caption(
                                        f"Original: {mistake} → Suggested: "
                                        f"{suggestion or 'See correction above'}"
                                    )

                        record_practice(name, activity="grammar")

            except Exception as error:
                st.error(f"Grammar checking error: {error}")


# =====================================================
# 8. HR INTERVIEW
# =====================================================

elif page == "💼 HR Interview":
    show_header(
        "💼 HR Interview Practice",
        "Prepare for common HR interview questions",
    )

    st.write("Practise answering frequently asked HR interview questions.")

    try:
        questions = get_interview_questions()

        if not questions:
            st.warning("No interview questions are currently available.")
        else:
            selected_question = st.selectbox(
                "Choose an interview question:",
                questions,
                key="hr_question",
            )
            st.info(f"🎯 Interview Question: {selected_question}")

            answer = st.text_area(
                "Type your interview answer:",
                placeholder="Start writing your answer here...",
                height=180,
                key="hr_answer",
            )

            if st.button("Submit My Answer", key="hr_submit"):
                if not name:
                    st.warning("Please enter your name in the sidebar.")
                elif not answer.strip():
                    st.warning("Please enter your answer first.")
                else:
                    word_count = len(answer.split())
                    st.success("Your answer has been submitted!")
                    st.subheader("📝 Your Answer")
                    st.info(answer)
                    st.metric("Total Words", word_count)

                    if word_count < 30:
                        st.warning(
                            "Try to provide more detail. Aim for approximately "
                            "40–100 words."
                        )
                    elif word_count <= 150:
                        st.success("Good! Your answer has a reasonable length.")
                    else:
                        st.info(
                            "Your answer is detailed. Try to keep interview "
                            "answers concise."
                        )

                    record_practice(name, activity="hr_interview")
                    st.info(
                        "💡 Tip: Give clear, relevant answers and include "
                        "examples whenever possible."
                    )

    except Exception as error:
        st.error(f"Unable to load HR interview questions: {error}")


# =====================================================
# 9. AI INTERVIEW
# =====================================================

elif page == "🎤 AI Interview":
    show_header(
        "🎤 AI Interview Practice",
        "Get feedback on your interview answers",
    )

    st.write(
        "Select a question, write your answer, and receive "
        "your interview performance evaluation."
    )

    try:
        questions = get_interview_questions()

        if not questions:
            st.warning("No interview questions are available.")
        else:
            selected_question = st.selectbox(
                "Choose an interview question:",
                questions,
                key="ai_question",
            )
            st.info(f"🎯 Your Question: {selected_question}")

            answer = st.text_area(
                "Write your interview answer:",
                placeholder="Type your answer here...",
                height=180,
                key="ai_answer",
            )

            if st.button("🚀 Evaluate My Answer", key="ai_evaluate"):
                if not name:
                    st.warning("Please enter your name in the sidebar.")
                elif not answer.strip():
                    st.warning("Please enter your answer first.")
                else:
                    try:
                        with st.spinner("Evaluating your answer..."):
                            result = evaluate_answer(answer.strip())

                        if not isinstance(result, dict):
                            st.error("The evaluation service returned an invalid result.")
                        else:
                            try:
                                total_score = float(result.get("total_score", 0))
                                total_score = max(0.0, min(100.0, total_score))
                            except (TypeError, ValueError):
                                total_score = None

                            if total_score is None:
                                st.error("The evaluation result has an invalid total score.")
                            else:
                                record_practice(name, activity="ai_interview")
                                st.success("Your answer has been evaluated!")
                                st.divider()
                                st.subheader("📊 Your Interview Score")
                                st.metric("Total Score", f"{total_score:.0f}/100")
                                st.progress(total_score / 100)

                                st.subheader("📌 Score Breakdown")
                                score_col1, score_col2 = st.columns(2)

                                with score_col1:
                                    st.metric("Grammar", f"{result.get('grammar', 0)}/25")
                                    st.metric("Vocabulary", f"{result.get('vocabulary', 0)}/15")
                                    st.metric("Structure", f"{result.get('structure', 0)}/20")

                                with score_col2:
                                    st.metric("Clarity", f"{result.get('clarity', 0)}/15")
                                    st.metric("Completeness", f"{result.get('completeness', 0)}/25")
                                    st.metric(
                                        "Word Count",
                                        result.get("word_count", len(answer.split())),
                                    )

                                for heading, key, empty_message, display_func in [
                                    (
                                        "🌟 Your Strengths",
                                        "strengths",
                                        "Keep practising to identify your communication strengths.",
                                        st.success,
                                    ),
                                    (
                                        "📌 Areas to Improve",
                                        "improvements",
                                        "Continue improving your grammar and sentence structure.",
                                        st.warning,
                                    ),
                                    (
                                        "💡 Suggestions",
                                        "suggestions",
                                        "Practise English every day to improve your confidence.",
                                        st.info,
                                    ),
                                ]:
                                    st.subheader(heading)
                                    items = result.get(key, [])
                                    if isinstance(items, str):
                                        items = [items]
                                    if items:
                                        for item in items:
                                            display_func(str(item))
                                    else:
                                        st.info(empty_message)

                    except Exception as error:
                        st.error(f"Unable to evaluate your answer: {error}")

    except Exception as error:
        st.error(f"Unable to load AI interview questions: {error}")


# =====================================================
# 10. VOCABULARY QUIZ
# =====================================================

elif page == "🧠 Vocabulary Quiz":
    show_header(
        "🧠 Interactive Vocabulary Quiz",
        "Learn new words and test your English vocabulary",
    )

    st.write("Answer multiple-choice questions and earn experience points.")

    if st.button("🚀 Start Vocabulary Quiz", key="start_quiz"):
        try:
            new_questions = get_vocabulary_quiz()

            if not new_questions:
                st.warning("No vocabulary questions are available.")
            else:
                valid_questions = all(
                    isinstance(question, dict)
                    and {"question", "options", "answer"}.issubset(question)
                    and isinstance(question["options"], list)
                    and len(question["options"]) >= 2
                    and question["answer"] in question["options"]
                    for question in new_questions
                )

                if not valid_questions:
                    st.error(
                        "Vocabulary questions have an invalid format. "
                        "Check backend/vocabulary.py."
                    )
                else:
                    st.session_state.quiz_run_id += 1
                    st.session_state.quiz_questions = new_questions
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_score = 0
                    st.session_state.quiz_xp = 0
                    st.rerun()

        except Exception as error:
            st.error(f"Unable to start quiz: {error}")

    if st.session_state.quiz_questions:
        questions = st.session_state.quiz_questions
        total_questions = len(questions)

        st.info(f"📚 Total Questions: {total_questions}")

        with st.form(key=f"vocabulary_form_{st.session_state.quiz_run_id}"):
            for index, question in enumerate(questions):
                st.subheader(f"Question {index + 1}")
                st.write(question["question"])

                st.radio(
                    "Choose your answer:",
                    question["options"],
                    key=f"quiz_{st.session_state.quiz_run_id}_{index}",
                    disabled=st.session_state.quiz_submitted,
                )

            submitted = st.form_submit_button(
                "Submit Quiz",
                disabled=st.session_state.quiz_submitted,
            )

        if submitted and not st.session_state.quiz_submitted:
            score = 0
            for index, question in enumerate(questions):
                selected = st.session_state.get(
                    f"quiz_{st.session_state.quiz_run_id}_{index}"
                )
                if selected == question["answer"]:
                    score += 1

            st.session_state.quiz_submitted = True
            st.session_state.quiz_score = score
            st.session_state.quiz_xp = score * 10

            if name:
                try:
                    record_practice(name, activity="vocabulary")
                except Exception as error:
                    st.warning(f"Your quiz score was saved locally, but progress update failed: {error}")

            st.rerun()

        if st.session_state.quiz_submitted:
            score = st.session_state.quiz_score
            percentage = (score / total_questions) * 100 if total_questions else 0

            st.divider()
            st.subheader("🏆 Your Quiz Results")
            col1, col2, col3 = st.columns(3)

            col1.metric("Your Score", f"{score}/{total_questions}")
            col2.metric("Percentage", f"{percentage:.0f}%")
            col3.metric("XP Earned", f"+{st.session_state.quiz_xp} ⭐")

            st.progress(percentage / 100)
            st.subheader("📝 Answer Review")

            for index, question in enumerate(questions):
                st.write(f"**Question {index + 1}: {question['question']}**")
                selected_answer = st.session_state.get(
                    f"quiz_{st.session_state.quiz_run_id}_{index}"
                )

                if selected_answer == question["answer"]:
                    st.success("✅ Correct answer!")
                else:
                    st.error(f"❌ Your answer: {selected_answer or 'Not answered'}")
                    st.info(f"Correct answer: {question['answer']}")

                st.caption(
                    question.get(
                        "explanation",
                        "Review this word and practise using it.",
                    )
                )

            if score == total_questions:
                st.balloons()
                st.success("🌟 Excellent! You achieved a perfect score!")
            elif percentage >= 60:
                st.success("👏 Good job! Keep practising.")
            else:
                st.warning("📚 Keep learning. Practice makes you better!")

            st.info("💡 Review the explanations and use these words in daily conversations.")

            if st.button("🔄 Restart Quiz", key="restart_quiz"):
                st.session_state.quiz_questions = []
                st.session_state.quiz_submitted = False
                st.session_state.quiz_score = 0
                st.session_state.quiz_xp = 0
                st.rerun()

    else:
        st.info("Click 'Start Vocabulary Quiz' to begin your test.")



# =====================================================
# 11. VOICE ASSISTANT
# =====================================================

elif page == "🎙️ Voice Assistant":
    show_header(
        "🎙️ Voice Assistant",
        "Speak, convert your voice into text, translate, and listen",
    )

    st.write(
        "Record your speech, convert it into text, edit the sentence, "
        "translate it, and listen to the spoken version."
    )

    languages = {
        "English": ("en-IN", "en"),
        "Telugu": ("te-IN", "te"),
        "Hindi": ("hi-IN", "hi"),
        "Tamil": ("ta-IN", "ta"),
        "Kannada": ("kn-IN", "kn"),
    }

    col1, col2 = st.columns(2)
    with col1:
        source_language = st.selectbox(
            "Speech language", list(languages.keys()), index=0, key="voice_source_language"
        )
    with col2:
        target_language = st.selectbox(
            "Translate into", list(languages.keys()), index=1, key="voice_target_language"
        )

    speech_code, source_code = languages[source_language]
    _, target_code = languages[target_language]

    if "voice_text" not in st.session_state:
        st.session_state.voice_text = ""
    if "voice_editor" not in st.session_state:
        st.session_state.voice_editor = st.session_state.voice_text
    if "voice_translation" not in st.session_state:
        st.session_state.voice_translation = ""

    st.subheader("🎤 Step 1: Record your voice")
    audio_file = st.audio_input("Click to record your speech")

    if audio_file is not None:
        st.audio(audio_file)
        if st.button("Convert Voice to Text", key="convert_voice"):
            with st.spinner("Converting your speech..."):
                spoken_text, error = transcribe_audio(audio_file, speech_code)
            if error:
                st.error(error)
            elif spoken_text:
                st.session_state.voice_text = spoken_text
                st.session_state.voice_editor = spoken_text
                st.session_state.voice_translation = ""
                st.success("Your speech was converted successfully!")
                st.rerun()

    st.subheader("✍️ Step 2: Review your text")
    edited_text = st.text_area(
        "You can edit your converted sentence here",
        key="voice_editor",
        height=130,
        placeholder="Your converted speech will appear here. You can also type text.",
    )
    st.session_state.voice_text = edited_text

    action_col1, action_col2 = st.columns(2)
    with action_col1:
        if st.button("🌐 Translate Text", key="translate_voice_text"):
            if not edited_text.strip():
                st.warning("Please record or enter some text first.")
            else:
                with st.spinner("Translating your text..."):
                    translated, error = translate_text(
                        edited_text.strip(), source_code, target_code
                    )
                if error:
                    st.error(error)
                elif translated:
                    st.session_state.voice_translation = translated
                    st.success("Translation completed!")

    with action_col2:
        if st.button("🔊 Speak My Text", key="speak_voice_text"):
            if not edited_text.strip():
                st.warning("Please record or enter some text first.")
            else:
                with st.spinner("Generating speech..."):
                    audio_bytes = generate_speech(edited_text.strip(), source_code)
                if audio_bytes:
                    st.audio(audio_bytes, format="audio/mp3")
                else:
                    st.error("Could not generate speech. Please try again.")

    if st.session_state.voice_translation:
        st.subheader("🌍 Translated Text")
        st.success(st.session_state.voice_translation)
        if st.button("🔊 Listen to Translation", key="speak_translation"):
            with st.spinner("Generating translated speech..."):
                translated_audio = generate_speech(
                    st.session_state.voice_translation, target_code
                )
            if translated_audio:
                st.audio(translated_audio, format="audio/mp3")
            else:
                st.error("Could not generate translated speech.")

    st.caption(
        "Note: Speech recognition, translation, and text-to-speech require "
        "an internet connection. Recognition accuracy may vary with noise and pronunciation."
    )


# =====================================================
# 12. LEARNING PROGRESS
# =====================================================

elif page == "🏆 Learning Progress":
    show_header(
        "🏆 Your Learning Progress",
        "Track your English learning journey and achievements",
    )

    if not name:
        st.warning("Please enter your name in the sidebar to view your progress.")
    else:
        st.success(f"Welcome to your progress dashboard, {name}!")

        try:
            progress = get_progress(name)

            if not isinstance(progress, dict):
                st.error("Unable to retrieve your progress data.")
            else:
                current_streak = progress.get("current_streak", 0)
                longest_streak = progress.get("longest_streak", 0)
                total_days = progress.get("total_days", 0)
                xp = progress.get("xp", 0)
                badges = progress.get("badges", [])

                st.subheader("🔥 Your Performance Dashboard")
                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Current Streak 🔥", current_streak)
                    st.metric("Practice Days 📅", total_days)

                with col2:
                    st.metric("Longest Streak 🏆", longest_streak)
                    st.metric("Total XP ⭐", xp)

                st.divider()
                st.subheader("🏅 Your Achievement Badges")

                if badges:
                    for badge in badges:
                        st.success(f"🏆 {badge}")
                else:
                    st.info("Complete your first practice to unlock an achievement badge!")

                st.divider()
                st.subheader("🌟 Keep Improving!")
                st.write(
                    "Practise grammar, interview questions, and vocabulary "
                    "regularly to improve your English."
                )
                st.info(
                    "Your daily consistency helps you build confidence "
                    "and communication skills."
                )

        except Exception as error:
            st.error(f"Unable to load your learning progress: {error}")


# =====================================================
# 13. ONE FOOTER ONLY
# =====================================================

show_footer()
