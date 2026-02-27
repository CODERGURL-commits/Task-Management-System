from datetime import datetime

def validate_task_title(title):
    # return true if title is not empty
    return bool(title.strip())
    
def validate_task_description(description):
    # return true if description is not empty
    return bool(description.strip())

def validate_due_date(due_date):
    # checks if string matches yyy-mm-dd format
    try:
        datetime.strptime(due_date, "%y-%m-%d")
        return True
    except ValueError:
        return False