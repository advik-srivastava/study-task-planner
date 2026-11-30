"""Very simple tests. Run: python test_basic.py"""

from main import priority_points, valid_date

assert priority_points(0, 3) == 6   # Today, difficult
assert priority_points(3, 2) == 4   # Within 3 days, medium
assert priority_points(10, 1) == 2  # Far away, easy
assert valid_date("2026-11-25") is True
assert valid_date("2026-02-30") is False
assert valid_date("25-11-2026") is False

print("All 6 basic tests passed.")
