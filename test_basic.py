# Basic tests for the Study Task Planner.
# Run with: python test_basic.py

from main import get_urgency, get_priority


def make_task(title, days_left, difficulty):
    return {"title": title, "subject": "CTP", "days_left": days_left,
            "difficulty": difficulty, "status": "Pending"}


# Urgency at the boundaries
assert get_urgency(1) == 3      # due tomorrow
assert get_urgency(3) == 2      # due in 3 days
assert get_urgency(4) == 1      # due in 4 days

# Priority = urgency + difficulty
assert get_priority(make_task("A", 1, 3)) == 6    # highest possible
assert get_priority(make_task("B", 10, 1)) == 2   # lowest possible

# Highest priority comes first, ties keep their order
tasks = [make_task("Tie A", 10, 2), make_task("Tie B", 20, 2), make_task("Top", 1, 3)]
ordered = sorted(tasks, key=get_priority, reverse=True)
assert [t["title"] for t in ordered] == ["Top", "Tie A", "Tie B"]

print("All 6 basic tests passed.")
