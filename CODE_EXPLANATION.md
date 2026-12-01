# Understanding the Code

The program uses only what we learned in the CTP lectures: variables, `if / elif / else`, `while` and `for` loops, lists, dictionaries, functions with parameters, `try / except`, and `sorted()` with `key=`.

## Functions in `main.py`

| Function | Who | What it does |
|---|---|---|
| `main()` | Advik | Starts with an empty task list and shows the menu again and again until the user picks 6. |
| `add_task(tasks)` | Advik | Asks for name, subject, days left and difficulty, then adds a task dictionary to the list. |
| `show_tasks(tasks)` | Advik | Prints every task with a number in front of it. |
| `get_number(message, low, high)` | Yuvraj | Keeps asking until the user types a whole number in the allowed range. Uses `try / except ValueError`. |
| `mark_completed(tasks)` | Yuvraj | Shows the list, asks for a task number and changes that task's status to Done. |
| `get_urgency(days_left)` | Aarunya | Returns 3 if due in 1 day or less, 2 if due in 2–3 days, otherwise 1. |
| `get_priority(task)` | Aarunya | Returns urgency + difficulty. |
| `show_priority(tasks)` | Aarunya | Keeps only pending tasks and sorts them from highest priority to lowest. |
| `show_summary(tasks)` | Tarush | Counts done and pending tasks, and pending tasks per subject using a dictionary. |

`test_basic.py` (Tarush) checks the urgency boundaries, the highest and lowest priority, and the sorting order.

## How one task is stored

Each task is a dictionary. All tasks are kept in one list called `tasks`.

```python
{"title": "Python exercise", "subject": "CTP", "days_left": 1, "difficulty": 3, "status": "Pending"}
```

## One sample calculation

- Python exercise due tomorrow: `days_left = 1`, so urgency = `3`.
- Difficulty: hard = `3`.
- Priority = `3 + 3 = 6`, the highest possible. It goes to the top of the list.

## How the priority list is ordered

```python
ordered = sorted(pending, key=get_priority, reverse=True)
```

`sorted()` calls `get_priority` on every task and orders them by that number. `reverse=True` puts the biggest number first. Tasks with the same priority stay in the order they were added.

## Why `get_number` uses `while True` and `try / except`

`int(input(...))` crashes with a `ValueError` if the user types letters. The `try / except` catches that and asks again. The `while True` loop only ends when `return` sends back a number in the allowed range.

## Note: tasks are not saved to a file

Tasks are kept in a list while the program runs and are cleared when it closes. Saving to a file was left out to keep the program within what the course covered. It is listed as a future improvement.

## Questions each student should be able to answer

1. What is a list? How do we store task dictionaries in it?
2. What is a dictionary? Which five keys does each task have?
3. Why does `main()` use a `while True` loop, and how does it stop?
4. What does `if / elif / else` do in the menu?
5. What does `try / except ValueError` do in `get_number`?
6. Why do we pass `tasks` into each function as a parameter?
7. Why is the priority score a computational feature, not just data storage?
8. How would you change urgency so that due within 5 days gets 2 points?
9. What does `key=get_priority` mean in `sorted()`? What does `reverse=True` do?
10. What happens if two pending tasks have the same score? (They keep the order they were added in.)

## Practice modifications (do yourselves)

- Add a menu option to show only completed tasks.
- Change the high-urgency window from 1 day to 2 days.
- Add a menu option to delete a task.
