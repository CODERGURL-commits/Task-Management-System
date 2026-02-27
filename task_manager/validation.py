from datetime import datetime


def validate_task_title(title):
    print(f"Validating title: '{title}'")  # Debug
    result = bool(title and title.strip())
    print(f"Title valid: {result}")  # Debug
    return result


def validate_task_description(description):
    print(f"Validating description: '{description}'")  # Debug
    result = bool(description and description.strip())
    print(f"Description valid: {result}")  # Debug
    return result


def validate_due_date(due_date):
    print(f"Validating date: '{due_date}'")  # Debug
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        print(f"Date valid: True")  # Debug
        return True
    except ValueError as e:
        print(f"Date validation error: {e}")  # Debug
        return False
