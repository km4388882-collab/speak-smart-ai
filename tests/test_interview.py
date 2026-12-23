
from backend.interview import evaluate_answer


def test_evaluate_answer():
    answer = (
        "My name is Kiranmaye. "
        "I am a BTech student. "
        "I am hardworking and a quick learner. "
        "I want to improve my communication skills."
    )

    result = evaluate_answer(answer)

    assert result["total_score"] >= 0
    assert result["total_score"] <= 100
    assert result["grammar"] >= 0
    assert result["vocabulary"] >= 0
    assert result["structure"] >= 0
    assert result["clarity"] >= 0
    assert result["completeness"] >= 0


def test_empty_answer():
    result = evaluate_answer("")

    assert result["total_score"] >= 0
