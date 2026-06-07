from data.sample_tasks import get_sample_tasks
from src.sorter import hybrid_sort

def main():
    tasks = get_sample_tasks()

    print("\n--- ORIGINAL TASKS ---")
    for t in tasks:
        print(t)

    sorted_tasks = hybrid_sort(tasks)

    print("\n--- SORTED TASKS (HYBRID) ---")
    for t in sorted_tasks:
        print(t)


if __name__ == "__main__":
    main()