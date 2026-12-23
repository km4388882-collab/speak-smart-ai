
import requests


def validate_sentence(sentence):
    """Validate user input."""

    if not isinstance(sentence, str):
        return False, "Please enter text."

    sentence = sentence.strip()

    if not sentence:
        return False, "Please enter a sentence."

    if len(sentence) < 3:
        return False, "Please enter a longer sentence."

    if len(sentence) > 2000:
        return False, "Sentence is too long. Maximum 2000 characters."

    return True, sentence


def correct_grammar(sentence):
    """Check grammar using LanguageTool API."""

    url = "https://api.languagetool.org/v2/check"

    data = {
        "text": sentence,
        "language": "en-US"
    }

    try:
        response = requests.post(
            url,
            data=data,
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

        corrections = []

        for match in result["matches"]:

            offset = match["offset"]
            length = match["length"]

            original_word = sentence[offset:offset + length]

            if not match["replacements"]:
                continue

            suggestion = match["replacements"][0]["value"]

            # Fix common informal greeting mistakes
            if original_word.lower() in ["hii", "hiii", "hiiii"]:
                suggestion = "Hi"

            corrections.append({
                "mistake": original_word,
                "suggestion": suggestion,
                "message": match["message"],
                "offset": offset,
                "length": length
            })

        return corrections

    except requests.RequestException:
        return None
