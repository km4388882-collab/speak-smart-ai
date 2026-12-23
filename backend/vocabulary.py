import random
from datetime import date

VOCABULARY = [
    {
        "word": "Confident",
        "meaning": "Feeling sure about yourself.",
        "telugu": "ఆత్మవిశ్వాసం",
        "example": "I am confident about my interview.",
        "synonyms": ["Self-assured", "Positive"],
        "antonyms": ["Nervous", "Insecure"]
    },
    {
        "word": "Improve",
        "meaning": "To make something better.",
        "telugu": "మెరుగుపరచడం",
        "example": "I want to improve my English.",
        "synonyms": ["Develop", "Enhance"],
        "antonyms": ["Worsen", "Damage"]
    },
    {
        "word": "Achieve",
        "meaning": "To successfully reach a goal.",
        "telugu": "సాధించడం",
        "example": "I want to achieve my career goals.",
        "synonyms": ["Accomplish", "Attain"],
        "antonyms": ["Fail", "Lose"]
    },
    {
        "word": "Brave",
        "meaning": "Showing courage in difficult situations.",
        "telugu": "ధైర్యవంతమైన",
        "example": "Be brave and face your challenges.",
        "synonyms": ["Courageous", "Fearless"],
        "antonyms": ["Cowardly", "Afraid"]
    },
    {
        "word": "Hesitate",
        "meaning": "To pause because you are unsure.",
        "telugu": "సంకోచించడం",
        "example": "Don't hesitate to ask questions.",
        "synonyms": ["Pause", "Waver"],
        "antonyms": ["Proceed", "Decide"]
    },
    {
        "word": "Opportunity",
        "meaning": "A chance to do something valuable.",
        "telugu": "అవకాశం",
        "example": "This job is a great opportunity.",
        "synonyms": ["Chance", "Possibility"],
        "antonyms": ["Disadvantage", "Obstacle"]
    },
    {
        "word": "Polite",
        "meaning": "Showing good manners and respect.",
        "telugu": "మర్యాదపూర్వకమైన",
        "example": "Always be polite during an interview.",
        "synonyms": ["Respectful", "Courteous"],
        "antonyms": ["Rude", "Impolite"]
    },
    {
        "word": "Effort",
        "meaning": "The energy used to do something.",
        "telugu": "ప్రయత్నం",
        "example": "Success requires hard work and effort.",
        "synonyms": ["Attempt", "Endeavour"],
        "antonyms": ["Laziness", "Inactivity"]
    },
    {
        "word": "Honest",
        "meaning": "Someone who tells the truth.",
        "telugu": "నిజాయితీగల",
        "example": "Always be honest with others.",
        "synonyms": ["Truthful", "Sincere"],
        "antonyms": ["Dishonest", "Deceitful"]
    },
    {
        "word": "Determined",
        "meaning": "Having a strong decision to achieve something.",
        "telugu": "దృఢ నిశ్చయంతో ఉన్న",
        "example": "I am determined to get a good job.",
        "synonyms": ["Dedicated", "Committed"],
        "antonyms": ["Uncertain", "Indecisive"]
    }
]


def get_daily_words():
    day_number = date.today().toordinal()
    start = (day_number * 5) % len(VOCABULARY)

    return [
        VOCABULARY[(start + i) % len(VOCABULARY)]
        for i in range(5)
    ]
def get_vocabulary_quiz():
    questions = [
        {
            "question": "What is the meaning of Opportunity?",
            "options": [
                "A chance to do something",
                "A difficult problem",
                "A failure",
                "An obstacle"
            ],
            "answer": "A chance to do something",
            "explanation": "Opportunity means a chance to do something valuable."
        },
        {
            "question": "What is the opposite of Honest?",
            "options": [
                "Truthful",
                "Sincere",
                "Dishonest",
                "Kind"
            ],
            "answer": "Dishonest",
            "explanation": "Dishonest means not telling the truth."
        },
        {
            "question": "What does Effort mean?",
            "options": [
                "Laziness",
                "Attempt or hard work",
                "Fear",
                "Rest"
            ],
            "answer": "Attempt or hard work",
            "explanation": "Effort means the energy used to achieve something."
        },
        {
            "question": "What is a synonym of Polite?",
            "options": [
                "Rude",
                "Angry",
                "Courteous",
                "Lazy"
            ],
            "answer": "Courteous",
            "explanation": "Courteous means showing good manners and respect."
        },
        {
            "question": "What does Determined mean?",
            "options": [
                "Uncertain",
                "Indecisive",
                "Having a strong decision",
                "Careless"
            ],
            "answer": "Having a strong decision",
            "explanation": "Determined means firmly deciding to achieve something."
        }
    ]

    random.shuffle(questions)
    return questions