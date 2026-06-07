from data.sample_tasks import get_sample_tasks
from src.sorter import hybrid_sort
from src.scheduler import TaskScheduler
from src.analytics import Analytics

def main():
    tasks = get_sample_tasks()

    print("\n--- INPUT TASKS ---")
    for t in tasks:
        print(t)

    sorted_tasks = hybrid_sort(tasks)

    
    scheduler = TaskScheduler(sorted_tasks)
    scheduler.build_heap()
    scheduler.schedule()
    scheduler.report()

    # NEW: Analytics layer
    analytics = Analytics(scheduler)
    analytics.report()

    analytics.export_report()


if __name__ == "__main__":
    main()