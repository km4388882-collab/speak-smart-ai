
import json
from pathlib import Path
from datetime import date, timedelta

PROGRESS_FILE = Path(__file__).parent / "progress.json"


def load_progress():
    if not PROGRESS_FILE.exists():
        return {}

    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(data):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def calculate_streak(dates):
    practiced = set(dates)
    today = date.today()

    current_streak = 0
    check_date = today

    if check_date.isoformat() not in practiced:
        check_date -= timedelta(days=1)

    while check_date.isoformat() in practiced:
        current_streak += 1
        check_date -= timedelta(days=1)

    longest_streak = 0
    streak = 0
    previous_date = None

    for day in sorted(practiced):
        current_date = date.fromisoformat(day)

        if previous_date and (
            current_date - previous_date
        ).days == 1:
            streak += 1
        else:
            streak = 1

        longest_streak = max(longest_streak, streak)
        previous_date = current_date

    return current_streak, longest_streak


def record_practice(name, activity="grammar"):
    data = load_progress()
    user = name.strip().lower()

    if user not in data:
        data[user] = {
            "practice_dates": [],
            "xp": 0,
            "xp_events": [],
            "bonus_events": []
        }

    profile = data[user]

    # Support existing progress records
    profile.setdefault("practice_dates", [])
    profile.setdefault("xp", 0)
    profile.setdefault("xp_events", [])
    profile.setdefault("bonus_events", [])

    today = date.today().isoformat()

    if today not in profile["practice_dates"]:
        profile["practice_dates"].append(today)
        profile["practice_dates"].sort()

    # Award XP once per activity per day
    xp_rewards = {
        "grammar": 10,
        "interview": 15
    }

    if activity not in xp_rewards:
        raise ValueError("Unknown practice activity")

    event = f"{today}:{activity}"

    if event not in profile["xp_events"]:
        profile["xp"] += xp_rewards[activity]
        profile["xp_events"].append(event)

    # Calculate streak bonuses
    current_streak, _ = calculate_streak(
        profile["practice_dates"]
    )

    for milestone, bonus in [(3, 20), (7, 50)]:
        bonus_event = f"streak:{milestone}"

        if (
            current_streak >= milestone
            and bonus_event not in profile["bonus_events"]
        ):
            profile["xp"] += bonus
            profile["bonus_events"].append(bonus_event)

    save_progress(data)

    return get_progress(name)


def get_progress(name):
    data = load_progress()
    user = name.strip().lower()

    profile = data.get(user, {})

    dates = profile.get("practice_dates", [])

    current_streak, longest_streak = calculate_streak(dates)

    total_xp = profile.get("xp", 0)
    total_days = len(set(dates))

    badges = []

    if total_days >= 1:
        badges.append("First Steps")

    if longest_streak >= 3:
        badges.append("Consistency Champion")

    if total_xp >= 100:
        badges.append("Dedicated Learner")

    if total_xp >= 500:
        badges.append("English Master")

    return {
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "total_days": total_days,
        "xp": total_xp,
        "badges": badges
    }
