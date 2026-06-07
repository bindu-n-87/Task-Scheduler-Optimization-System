from data.sample_tasks import get_sample_tasks
from src.sorter import hybrid_sort
from src.scheduler import TaskScheduler

def main():
    tasks = get_sample_tasks()

    print("\n--- ORIGINAL TASKS ---")
    for t in tasks:
        print(t)

    sorted_tasks = hybrid_sort(tasks)

    print("\n--- SORTED TASKS ---")
    for t in sorted_tasks:
        print(t)

    scheduler = TaskScheduler(sorted_tasks)
    scheduler.build_heap()
    scheduler.schedule()
    scheduler.report()


if __name__ == "__main__":
    main()