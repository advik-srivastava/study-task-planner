"""Basic Python mini project: Student Study Task Planner.
Run: python main.py
"""

import csv
from datetime import datetime, date

FILE_NAME = "tasks.csv"


def load_tasks():
    tasks = []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Skip rows that were damaged by hand-editing the file.
                if valid_date(row["deadline"]) and row["difficulty"] in ("1", "2", "3"):
                    tasks.append(row)
    except FileNotFoundError:
        pass  # The file will be created when the first task is saved.
    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["title", "subject", "deadline", "difficulty", "status"])
        for task in tasks:
            writer.writerow([task["title"], task["subject"],
                             task["deadline"], task["difficulty"], task["status"]])


def valid_date(text):
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def days_left(task):
    deadline = datetime.strptime(task["deadline"], "%Y-%m-%d").date()
    return (deadline - date.today()).days


def priority_points(days, difficulty):
    # More urgent or more difficult work gets a higher score.
    if days <= 1:
        urgency = 3
    elif days <= 3:
        urgency = 2
    else:
        urgency = 1
    return urgency + difficulty


def task_score(task):
    return priority_points(days_left(task), int(task["difficulty"]))


def show_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks found.")
        return
    for number, task in enumerate(tasks, 1):
        print(number, ".", task["title"], "|", task["subject"],
              "| Due:", task["deadline"], "|", task["status"])


def add_task(tasks):
    title = input("Task name: ").strip()
    subject = input("Subject: ").strip()
    deadline = input("Deadline (YYYY-MM-DD): ").strip()
    difficulty = input("Difficulty (1=Easy, 2=Medium, 3=Hard): ").strip()

    if title == "" or subject == "":
        print("Task name and subject cannot be empty.")
    elif not valid_date(deadline):
        print("Invalid date. Use YYYY-MM-DD, for example 2026-11-25.")
    elif difficulty not in ("1", "2", "3"):
        print("Difficulty must be 1, 2 or 3.")
    else:
        task = {"title": title, "subject": subject,
                "deadline": deadline, "difficulty": difficulty,
                "status": "Pending"}
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")


def show_priority(tasks):
    pending = []
    for task in tasks:
        if task["status"] == "Pending":
            pending.append(task)

    if len(pending) == 0:
        print("There are no pending tasks.")
        return

    # Bubble sort: compare neighbours and move the higher score forward.
    # Equal scores are never swapped, so they keep their original order.
    for i in range(len(pending)):
        for j in range(len(pending) - 1 - i):
            if task_score(pending[j + 1]) > task_score(pending[j]):
                pending[j], pending[j + 1] = pending[j + 1], pending[j]

    print("\nTasks to study first (highest score first):")
    for task in pending:
        print(task["title"], "|", task["subject"],
              "| Priority:", task_score(task),
              "| Days left:", days_left(task))


def mark_completed(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    number = input("Enter task number to mark completed: ").strip()
    if not number.isdigit():
        print("Please enter a valid task number.")
        return
    index = int(number) - 1
    if index < 0 or index >= len(tasks):
        print("Task number not found.")
        return
    if tasks[index]["status"] == "Done":
        print("This task is already completed.")
        return
    tasks[index]["status"] = "Done"
    save_tasks(tasks)
    print("Task marked as completed!")


def show_summary(tasks):
    done = 0
    pending = 0
    by_subject = {}
    for task in tasks:
        if task["status"] == "Done":
            done += 1
        else:
            pending += 1
            subject = task["subject"]
            if subject not in by_subject:
                by_subject[subject] = 0
            by_subject[subject] += 1

    print("Total tasks:", len(tasks))
    print("Completed:", done)
    print("Pending:", pending)
    print("Pending tasks by subject:")
    for subject in by_subject:
        print("-", subject, ":", by_subject[subject])


def main():
    tasks = load_tasks()
    while True:
        print("\n=== STUDENT STUDY TASK PLANNER ===")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Show priority list")
        print("4. Mark task completed")
        print("5. Show summary")
        print("6. Exit")
        choice = input("Choose 1-6: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            show_priority(tasks)
        elif choice == "4":
            mark_completed(tasks)
        elif choice == "5":
            show_summary(tasks)
        elif choice == "6":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid menu choice. Enter 1 to 6.")


if __name__ == "__main__":
    main()
