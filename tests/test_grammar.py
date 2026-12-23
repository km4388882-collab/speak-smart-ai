
from backend.grammar import validate_sentence


def test_valid_sentence():
    result, message = validate_sentence("I am learning English.")
    assert result is True


def test_empty_sentence():
    result, message = validate_sentence("")
    assert result is False


def test_short_sentence():
    result, message = validate_sentence("Hi")
    assert result is False
