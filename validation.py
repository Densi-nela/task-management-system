from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str):
        return False, "Title must be a string"

    if len(title.strip()) == 0:
        return False, "Title cannot be empty"

    if len(title) < 3:
        return False, "Title must be at least 3 characters long"

    return True, "Valid title"


def validate_task_description(description):
    if not isinstance(description, str):
        return False, "Description must be a string"

    if len(description.strip()) == 0:
        return False, "Description cannot be empty"

    if len(description) < 5:
        return False, "Description must be at least 5 characters long"

    return True, "Valid description"


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True, "Valid date"
    except ValueError:
        return False, "Due date must be in YYYY-MM-DD format"