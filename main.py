# Student Study Task Planner
# CTP Project - Bennett University (2026CSAE100)
# Tells a student which task to study first.
# Priority = urgency + difficulty


def get_number(message, low, high):
    """Keep asking until the user types a whole number from low to high."""
    while True:
        try:
            number = int(input(message))
            if number >= low and number <= high:
                return number
            print("Please enter a number from", low, "to", high)
        except ValueError:
            print("That is not a number. Try again.")


def get_urgency(days_left):
    """Return 3, 2 or 1 depending on how soon the task is due."""
    if days_left <= 1:
        return 3
    elif days_left <= 3:
        return 2
    else:
        return 1


def get_priority(task):
    """Priority = urgency + difficulty. Highest is 6, lowest is 2."""
    return get_urgency(task["days_left"]) + task["difficulty"]


def add_task(tasks):
    """Ask for a new task and add it to the list."""
    title = input("Task name: ").strip()
    subject = input("Subject: ").strip()
    if title == "" or subject == "":
        print("Task name and subject cannot be empty.")
        return

    days_left = get_number("Days left until deadline (0-365): ", 0, 365)
    difficulty = get_number("Difficulty (1 = easy, 2 = medium, 3 = hard): ", 1, 3)

    task = {
        "title": title,
        "subject": subject,
        "days_left": days_left,
        "difficulty": difficulty,
        "status": "Pending",
    }
    tasks.append(task)
    print("Task added!")


def show_tasks(tasks):
    """Print every task with a number in front of it."""
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    number = 1
    for task in tasks:
        print(number, ".", task["title"], "|", task["subject"],
              "| Days left:", task["days_left"],
              "| Difficulty:", task["difficulty"], "|", task["status"])
        number = number + 1


def show_priority(tasks):
    """Print pending tasks from highest priority to lowest."""
    pending = []
    for task in tasks:
        if task["status"] == "Pending":
            pending.append(task)

    if len(pending) == 0:
        print("No pending tasks.")
        return

    # sorted() puts the highest priority first.
    # Tasks with the same priority stay in the order they were added.
    ordered = sorted(pending, key=get_priority, reverse=True)

    print("Study in this order:")
    for task in ordered:
        print("-", task["title"], "| Priority:", get_priority(task),
              "| Days left:", task["days_left"])


def mark_completed(tasks):
    """Mark one task as Done."""
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    show_tasks(tasks)
    number = get_number("Task number to mark as done: ", 1, len(tasks))
    task = tasks[number - 1]

    if task["status"] == "Done":
        print("This task is already done.")
    else:
        task["status"] = "Done"
        print("Task marked as done!")


def show_summary(tasks):
    """Count done and pending tasks, and pending tasks per subject."""
    done = 0
    pending_by_subject = {}

    for task in tasks:
        if task["status"] == "Done":
            done = done + 1
        else:
            subject = task["subject"]
            if subject in pending_by_subject:
                pending_by_subject[subject] = pending_by_subject[subject] + 1
            else:
                pending_by_subject[subject] = 1

    print("Total tasks:", len(tasks))
    print("Done:", done)
    print("Pending:", len(tasks) - done)
    for subject, count in pending_by_subject.items():
        print("-", subject, ":", count, "pending")


def main():
    """Show the menu again and again until the user exits."""
    tasks = []

    while True:
        print()
        print("=== STUDENT STUDY TASK PLANNER ===")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Show priority list")
        print("4. Mark task as done")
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
            print("Goodbye! Keep studying.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
