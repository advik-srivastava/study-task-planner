# Student Study Task Planner

A menu-driven Python program that helps students decide **which task to study first**.

Bennett University · Computational Thinking and Programming (2026CSAE100) · Batch 100

![Priority list](screenshots/2-priority-list.png)

## Team

| Student | Enrollment number | Contribution |
|---|---|---|
| Advik Srivastava | S26SCEU2264 | Menu, adding tasks and viewing tasks |
| Yuvraj Kapoor | S26CSEU2266 | Number input checking and marking tasks done |
| Aarunya Singh Bhau | S26SCEU2274 | Priority score and ordering |
| Tarush Bharadwaj | S26CSEU2033 | Subject summary, testing and screenshots |

## What it does

1. **Add task**: name, subject, days left until the deadline (0–365) and difficulty 1–3, with input checks.
2. **View all tasks**: every task with its days left, difficulty and status.
3. **Show priority list**: pending tasks from highest priority to lowest.
4. **Mark task as done**: changes the task's status to Done.
5. **Show summary**: done vs pending, and pending tasks per subject.
6. **Exit**

Tasks are kept in a list while the program runs.

## How priority works

**Priority = urgency + difficulty**

| Days left | Urgency |
|---|---|
| 1 or less | 3 |
| 2–3 | 2 |
| 4 or more | 1 |

Difficulty is 1 (easy), 2 (medium) or 3 (hard). A hard task due tomorrow scores **3 + 3 = 6**, the highest possible. `sorted()` with `key=get_priority` and `reverse=True` then lists pending tasks from highest score to lowest. Tasks with equal scores keep the order they were added.

## Run it

Requires Python 3. No packages to install.

```bash
python main.py        # start the planner
python test_basic.py  # run the six basic tests
```

## Screenshots

| | |
|---|---|
| ![Add and view](screenshots/1-add-and-view.png) | ![Done and summary](screenshots/3-done-and-summary.png) |
| ![Input validation](screenshots/4-input-validation.png) | ![Tests](screenshots/5-tests.png) |

## Python concepts used

Variables and data types, `if / elif / else`, `while` and `for` loops, lists, dictionaries, functions with parameters and docstrings, `try / except ValueError`, and `sorted()` with `key=` and `reverse=True`.

## Files

| File | Purpose |
|---|---|
| `main.py` | The complete program |
| `test_basic.py` | Six basic tests of the urgency, priority and sorting |
| `DEMO_OUTPUT.txt` | Text output from a full demo run |
| `PROJECT_PROPOSAL.md` | Project proposal |
| `CODE_EXPLANATION.md` | Function-by-function explanation |
| `Project_Report.docx` | Project report |
| `screenshots/` | Program output screenshots |

## Future improvements

- Save tasks to a file so they stay after the program closes
- Search tasks by subject
- Edit or delete a task

## Acknowledgements

AI assistants (ChatGPT, Claude) helped with starter code, the report and the presentation. The team reviewed, tested and understood all of the code.
