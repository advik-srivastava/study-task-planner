# Understanding the Code

This project is intentionally written in beginner Python, mostly one small function per feature.

## Functions in `main.py`

| Function | What it does |
|---|---|
| `load_tasks()` | Opens `tasks.csv` and loads each row into a list of dictionaries. |
| `save_tasks(tasks)` | Saves the list to `tasks.csv`. |
| `valid_date(text)` | Checks whether the deadline is a real date in YYYY-MM-DD format. |
| `days_left(task)` | Subtracts today's date from the task's deadline. |
| `priority_points(days, difficulty)` | Adds urgency points and difficulty points. |
| `task_score(task)` | Calculates one task's priority using its deadline. |
| `show_tasks(tasks)` | Displays the numbered task list. |
| `add_task(tasks)` | Reads input, checks it, creates a dictionary, and saves. |
| `show_priority(tasks)` | Takes only pending tasks and puts higher scores first using two loops. |
| `mark_completed(tasks)` | Changes a task's status to Done and saves it. |
| `show_summary(tasks)` | Counts total, pending, done, and pending tasks by subject. |
| `main()` | Displays menu repeatedly until the user selects Exit. |

## One sample calculation

- Homework deadline: tomorrow, so `days = 1`.
- Difficulty: Hard = `3`.
- Urgency: `3` because deadline is within one day.
- Final priority: `3 + 3 = 6`.

## Why do we use two loops in priority?

The first loop chooses one position. The second checks later tasks. If a later task has a higher score, the tasks exchange positions. At the end, highest scores appear first. This simple comparison sorting is appropriate for a small list.

## Questions each student should be able to answer

1. What is a `list`? How do we store task dictionaries in a list?
2. What is a `dictionary`? Which keys does each task have?
3. Why do we use a `while True` loop in `main()`?
4. What does `if / elif / else` do?
5. What does `try/except ValueError` do in date validation?
6. Why do we need `save_tasks()` after changing tasks?
7. Why is a priority score a computational feature instead of only data storage?
8. What happens if the user enters a nonexistent date like 2026-02-30?
9. How would you change urgency so that due within 5 days gets 2 points?
10. What happens if two pending tasks have the same score?

## Practice modifications (do yourselves)

- Add a menu option to show only completed tasks.
- Change the high-urgency window from 1 day to 2 days.
- Count and print how many overdue tasks are still pending.
