import json
import os

class ReportGenerator:
    def __init__(self, scheduler, analytics):
        self.scheduler = scheduler
        self.analytics = analytics

    def generate_text_report(self):
        report_path = "outputs/report.txt"

        with open(report_path, "w") as f:
            f.write("TASK SCHEDULER OPTIMIZATION REPORT\n")
            f.write("=" * 40 + "\n\n")

            f.write("--- COMPLETED TASKS ---\n")
            for t in self.scheduler.completed:
                f.write(str(t) + "\n")

            f.write("\n--- MISSED TASKS ---\n")
            for t in self.scheduler.missed:
                f.write(str(t) + "\n")

            f.write("\n--- TIMELINE ---\n")
            for t in self.scheduler.timeline:
                f.write(f"{t}\n")

            f.write("\n--- ANALYTICS ---\n")
            f.write(f"Completion Rate: {self.analytics.completion_rate():.2f}%\n")
            f.write(f"Miss Rate: {self.analytics.miss_rate():.2f}%\n")
            f.write(f"Profit Efficiency: {self.analytics.profit_efficiency():.2f}%\n")

        print("Text report generated:", report_path)

    def generate_json_report(self):
        report = {
            "completed": [t.name for t in self.scheduler.completed],
            "missed": [t.name for t in self.scheduler.missed],
            "timeline": self.scheduler.timeline,
            "analytics": {
                "completion_rate": self.analytics.completion_rate(),
                "miss_rate": self.analytics.miss_rate(),
                "profit_efficiency": self.analytics.profit_efficiency()
            }
        }

        report_path = "outputs/report.json"

        with open(report_path, "w") as f:
            json.dump(report, f, indent=4)

        print("JSON report generated:", report_path)