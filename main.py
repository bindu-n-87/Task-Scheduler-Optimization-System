from data.sample_tasks import get_sample_tasks

def main():
    tasks = get_sample_tasks()

    print("\n--- TASK INPUT LIST ---")
    for task in tasks:
        print(task)

if __name__ == "__main__":
    main()