def sort_by_deadline(tasks):
    """
    Sort tasks by earliest deadline first (EDF strategy)
    """
    return sorted(tasks, key=lambda task: task.deadline)


def sort_by_priority(tasks):
    """
    Sort tasks by highest priority first
    """
    return sorted(tasks, key=lambda task: task.priority, reverse=True)


def hybrid_sort(tasks):
    """
    Hybrid strategy:
    1. Group by deadline urgency
    2. Within that, prioritize high priority tasks
    """
    return sorted(tasks, key=lambda task: (task.deadline, -task.priority))