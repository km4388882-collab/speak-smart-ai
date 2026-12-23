
# ==========================================
# SPEAK SMART AI - INTERVIEW MODULE
# ==========================================


# 1. GET INTERVIEW QUESTIONS

def get_interview_questions():

    questions = [
        "Tell me about yourself.",
        "What are your strengths?",
        "What are your weaknesses?",
        "Why should we hire you?",
        "Where do you see yourself in five years?",
        "Why do you want to join our company?",
        "How do you handle challenges?",
        "Are you comfortable working in a team?",
        "What are your career goals?",
        "Do you have any questions for us?"
    ]

    return questions


# 2. GET QUESTION COUNT

def get_question_count():

    return len(get_interview_questions())


# 3. INTERVIEW ANSWER EVALUATION


def evaluate_answer(answer):

    # Handle empty answers
    if not isinstance(answer, str) or not answer.strip():
        return {
            "total_score": 0,
            "completeness": 0,
            "grammar": 0,
            "vocabulary": 0,
            "structure": 0,
            "clarity": 0,
            "word_count": 0,
            "strengths": [],
            "improvements": [],
            "suggestions": []
        }

    answer = answer.strip()
    words = answer.split()
    word_count = len(words)

    sentences = [
        s.strip()
        for s in answer.replace("!", ".")
        .replace("?", ".")
        .split(".")
        if s.strip()
    ]

    sentence_count = len(sentences)

    # COMPLETENESS - 25 MARKS
    if word_count >= 80:
        completeness = 25
    elif word_count >= 50:
        completeness = 20
    elif word_count >= 25:
        completeness = 15
    elif word_count >= 10:
        completeness = 10
    else:
        completeness = 5

    # GRAMMAR - 25 MARKS
    grammar = 25

    if answer[0].islower():
        grammar -= 5

    if answer[-1] not in ".!?":
        grammar -= 5

    if "  " in answer:
        grammar -= 3

    grammar = max(0, grammar)

    # VOCABULARY - 15 MARKS
    unique_words = set(
        word.lower().strip(".,!?")
        for word in words
    )

    vocabulary_ratio = len(unique_words) / word_count

    if vocabulary_ratio >= 0.75:
        vocabulary = 15
    elif vocabulary_ratio >= 0.60:
        vocabulary = 12
    elif vocabulary_ratio >= 0.45:
        vocabulary = 9
    else:
        vocabulary = 5

    # STRUCTURE - 20 MARKS
    if sentence_count >= 5:
        structure = 20
    elif sentence_count >= 3:
        structure = 15
    elif sentence_count >= 2:
        structure = 10
    else:
        structure = 5

    # CLARITY - 15 MARKS
    if 10 <= word_count <= 200 and sentence_count >= 2:
        clarity = 15
    elif word_count >= 5:
        clarity = 10
    else:
        clarity = 5

    # TOTAL SCORE
    total_score = (
        completeness + grammar + vocabulary
        + structure + clarity
    )

    # DETAILED FEEDBACK
    strengths = []
    improvements = []
    suggestions = []

    if grammar >= 20:
        strengths.append("Good basic grammar and punctuation.")
    else:
        improvements.append("Improve capitalization and punctuation.")
        suggestions.append("Start sentences with capital letters and use proper punctuation.")

    if vocabulary >= 12:
        strengths.append("Good vocabulary variety.")
    else:
        improvements.append("Improve vocabulary variety.")
        suggestions.append("Learn and use more descriptive English words.")

    if structure >= 15:
        strengths.append("Your answer has a good sentence structure.")
    else:
        improvements.append("Your answer needs better structure.")
        suggestions.append("Organize your answer into clear sentences.")

    if completeness >= 20:
        strengths.append("Your answer contains sufficient detail.")
    else:
        improvements.append("Your answer needs more details.")
        suggestions.append("Include relevant examples and explain your points.")

    if clarity >= 15:
        strengths.append("Your answer is easy to follow.")
    else:
        improvements.append("Improve answer clarity.")
        suggestions.append("Use simple and clear sentences.")

    return {
        "total_score": total_score,
        "completeness": completeness,
        "grammar": grammar,
        "vocabulary": vocabulary,
        "structure": structure,
        "clarity": clarity,
        "word_count": word_count,
        "strengths": strengths,
        "improvements": improvements,
        "suggestions": suggestions
    }
