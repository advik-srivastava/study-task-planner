# Project Proposal - Student Study Task Planner

**Course:** Computational Thinking and Programming (2026CSAE100)  
**University:** Bennett University  
**Batch:** 100  
**Sections:** 49 and 50

## Team

| Name | Enrollment Number |
|---|---|
| Advik Srivastava | S26SCEU2264 |
| Yuvraj Kapoor | S26CSEU2266 |
| Aarunya Singh Bhau | S26SCEU2274 |
| Tarush Bharadwaj | S26CSEU2033 |

## 1. Project Title
Student Study Task Planner

## 2. Problem Statement
Students have many assignments and deadlines. They sometimes forget work or do easy tasks first even when an urgent assignment is pending. This project helps keep tasks in one place and decide the order of work.

## 3. Intended Users
College students, especially first-year students.

## 4. Objectives
1. Add study tasks.
2. View pending and completed tasks.
3. Rank pending tasks using a simple priority score.
4. Mark tasks as completed.
5. Show a subject-wise task summary.

## 5. Main Features
- Add task with input checking (try / except)
- View all tasks
- Display tasks in priority order
- Mark a task completed
- Show counts of tasks by subject

## 6. Responsibilities
- **Advik:** menu and add/view features.
- **Yuvraj:** number input checking (`get_number`) and marking tasks done.
- **Aarunya:** simple priority calculation and ordering logic.
- **Tarush:** summary, tests and report screenshots.

All four must understand the complete program.

## 7. Basic Algorithm
1. Start with an empty list of tasks.
2. Show the main menu.
3. User chooses an option.
4. For Add: check the input and add a task dictionary to the list.
5. For Priority: calculate urgency + difficulty and sort pending tasks, highest first.
6. For Done: change the task's status to Done.
7. For Summary: count tasks by status and pending tasks by subject.
8. Return to the menu until the user chooses Exit.

## 8. Prototype
The working `main.py` includes all basic features. Screenshots of a full run are in the `screenshots/` folder.

## 9. Computational Feature
**Priority score = urgency points + difficulty (1-3).** Urgency is 3 for 1 day or less, 2 for 2-3 days, and 1 for 4+ days. `sorted()` with `key=get_priority` and `reverse=True` orders pending tasks from highest score to lowest.
