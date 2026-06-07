from src.data_loader import load_tasks_from_csv
from src.sorter import hybrid_sort
from src.scheduler import TaskScheduler
from src.analytics import Analytics
from src.report import ReportGenerator

from src.validator import TaskValidator
from src.visualizer import GanttChartGenerator

def main():
    tasks = load_tasks_from_csv("data/tasks.csv")

    valid_tasks, invalid_tasks = TaskValidator.validate(tasks)

    print("\n--- RUNNING TASK SCHEDULER ---")

    sorted_tasks = hybrid_sort(valid_tasks)

    scheduler = TaskScheduler(sorted_tasks)
    scheduler.build_heap()
    scheduler.schedule()

    analytics = Analytics(scheduler)

    scheduler.report()
    
    analytics.report()

    report = ReportGenerator(scheduler, analytics)
    report.generate_text_report()
    report.generate_json_report()

    GanttChartGenerator.generate(
        scheduler.timeline
    )

    print("\n--- VALIDATION REPORT ---")

    print(f"Valid Tasks: {len(valid_tasks)}")
    print(f"Invalid Tasks: {len(invalid_tasks)}")

    for item in invalid_tasks:
        print(
            f"{item['task'].name}: "
            + ", ".join(item["errors"])
        )


if __name__ == "__main__":
    main()