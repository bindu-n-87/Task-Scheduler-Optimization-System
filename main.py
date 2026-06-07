from src.data_loader import load_tasks_from_csv
from src.sorter import hybrid_sort
from src.scheduler import TaskScheduler
from src.analytics import Analytics
from src.report import ReportGenerator

def main():
    tasks = load_tasks_from_csv("data/tasks.csv")

    print("\n--- RUNNING TASK SCHEDULER ---")

    sorted_tasks = hybrid_sort(tasks)

    scheduler = TaskScheduler(sorted_tasks)
    scheduler.build_heap()
    scheduler.schedule()

    analytics = Analytics(scheduler)

    scheduler.report()
    
    analytics.report()

    report = ReportGenerator(scheduler, analytics)
    report.generate_text_report()
    report.generate_json_report()


if __name__ == "__main__":
    main()