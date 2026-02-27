# Import validation functions

from datetime import datetime
from .validation import validate_due_date, validate_task_description, validate_task_title

# Define tasks list
tasks = []

# Implement add_task function


def add_task(title, description, due_date):
    print(f"\n--- Adding task ---")
    print(f"Title: '{title}'")
    print(f"Description: '{description}'")
    print(f"Due date: '{due_date}'")

    title_valid = validate_task_title(title)
    desc_valid = validate_task_description(description)
    date_valid = validate_due_date(due_date)

    print(
        f"Validation results - Title: {title_valid}, Desc: {desc_valid}, Date: {date_valid}")

    if title_valid and desc_valid and date_valid:
        task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "complete": False
        }
        tasks.append(task)
        print("Task added successfully!")
    else:
        print("Failed to add task: Invalid input data.")
# Implement mark_task_as_complete function


def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["complete"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["complete"]]
    for i, task in enumerate(pending):
        print(f"{i}. {task['title']} (Due: {task['due_date']})")

# Implement calculate_progress function


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0
    completed_count = sum(1 for t in tasks if t["complete"])
    progress = (completed_count / len(tasks)) * 100
    return progress
