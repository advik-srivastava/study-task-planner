# Student Study Task Planner

A menu-driven Python program that helps students decide **which task to study first**.

Bennett University · Computational Thinking and Programming (2026CSAE100) · Batch 100

![Priority list](screenshots/2-priority-list.png)

## Team

| Student | Enrollment number | Contribution |
|---|---|---|
| Advik Srivastava | S26SCEU2264 | Menu, task input and viewing |
| Yuvraj Kapoor | S26CSEU2266 | CSV storage and marking tasks completed |
| Aarunya Singh Bhau | S26SCEU2274 | Priority score and ordering |
| Tarush Bharadwaj | S26CSEU2033 | Subject summary, testing and screenshots |

## What it does

1. **Add task**: title, subject, deadline (YYYY-MM-DD) and difficulty 1–3, with input checks.
2. **View all tasks**: every saved task with its due date and status.
3. **Show priority list**: pending tasks ranked from highest score to lowest.
4. **Mark task completed**: sets the status to Done and saves.
5. **Show summary**: completed vs pending, and pending tasks per subject.
6. **Exit**

Tasks are saved in `tasks.csv`, so nothing is lost between runs. The file starts empty, so the planner shows only the tasks you add.

## How priority works

**Priority = urgency + difficulty**

| Days left | Urgency |
|---|---|
| 1 or less (including overdue) | 3 |
| 2–3 | 2 |
| 4 or more | 1 |

Difficulty is 1 (easy), 2 (medium) or 3 (hard). A hard task due tomorrow scores **3 + 3 = 6**, the highest possible. A bubble sort (two `for` loops comparing neighbouring tasks) then orders the pending tasks from highest score to lowest. Tasks with equal scores are never swapped, so they keep their original order.

## Run it

Requires Python 3. No external packages; only the built-in `csv` and `datetime` modules.

```bash
python main.py        # start the planner
python test_basic.py  # run the six basic tests
```

Run both commands from inside the project folder, because `tasks.csv` is read from the current folder.

## Screenshots

| | |
|---|---|
| ![Add and view](screenshots/1-add-and-view.png) | ![Complete and summary](screenshots/3-complete-and-summary.png) |
| ![Input validation](screenshots/4-input-validation.png) | ![Tests](screenshots/5-tests.png) |

## Python concepts used

Variables and data types, conditions (`if / elif / else`), `while` and `for` loops, lists and dictionaries, functions, CSV file handling, `try / except` for date validation, and date arithmetic with `datetime`.

## Files

| File | Purpose |
|---|---|
| `main.py` | The complete program |
| `tasks.csv` | Saved tasks (starts empty) |
| `test_basic.py` | Six basic tests of the priority score and date validation |
| `DEMO_OUTPUT.txt` | Text output from a full demo run |
| `PROJECT_PROPOSAL.md` | Project proposal |
| `CODE_EXPLANATION.md` | Function-by-function explanation |
| `Project_Report.docx` | Project report |
| `screenshots/` | Program output screenshots |

## Future improvements

- Search tasks by subject
- Edit an existing task
- Count overdue tasks that are still pending

## Acknowledgements

Python documentation for `csv` and `datetime`. AI assistants (ChatGPT, Claude) helped with starter code, the report and the presentation. The team reviewed, tested and understood all of the code.
