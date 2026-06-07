from data.sample_tasks import get_sample_tasks
from src.sorter import hybrid_sort
from src.scheduler import TaskScheduler
from src.analytics import Analytics
from src.report import ReportGenerator

def main():
    tasks = get_sample_tasks()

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