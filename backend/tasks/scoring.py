from datetime import date, datetime

def calculate_task_score(task):
    """
    task = {
        "title": "...",
        "due_date": "2025-11-30",
        "estimated_hours": 3,
        "importance": 8,
        "dependencies": [...]
    }
    Returns a priority score (higher = more important)
    """
    score = 0

    # --- URGENCY ---
    today = date.today()

    try:
        due = datetime.strptime(task.get("due_date", ""), "%Y-%m-%d").date()
        days_left = (due - today).days
    except:
        days_left = 9999  # no due date or invalid date

    if days_left < 0:
        score += 100    # overdue = very high priority
    elif days_left <= 3:
        score += 50     # due soon
    elif days_left <= 7:
        score += 25

    # --- IMPORTANCE ---
    importance = int(task.get("importance", 5))
    score += importance * 5

    # --- EFFORT (quick wins) ---
    effort = int(task.get("estimated_hours", 1))
    if effort < 2:
        score += 10     # quick task bonus

    # --- DEPENDENCIES ---
    deps = task.get("dependencies", [])
    if deps:
        score += 5      # depends on other tasks → slight boost

    return score
