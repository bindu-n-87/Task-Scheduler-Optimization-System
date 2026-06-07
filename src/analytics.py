import csv

class Analytics:
    def __init__(self, scheduler):
        self.scheduler = scheduler

    def completion_rate(self):
        total = len(self.scheduler.completed) + len(self.scheduler.missed)
        if total == 0:
            return 0
        return len(self.scheduler.completed) / total * 100

    def miss_rate(self):
        total = len(self.scheduler.completed) + len(self.scheduler.missed)
        if total == 0:
            return 0
        return len(self.scheduler.missed) / total * 100

    def profit_efficiency(self):
        total_possible_profit = sum(t.profit for t in self.scheduler.tasks)
        if total_possible_profit == 0:
            return 0
        return (self.scheduler.total_profit / total_possible_profit) * 100

    def report(self):
        print("\n--- PERFORMANCE ANALYTICS ---")
        print(f"Completion Rate: {self.completion_rate():.2f}%")
        print(f"Miss Rate: {self.miss_rate():.2f}%")
        print(f"Profit Efficiency: {self.profit_efficiency():.2f}%")
    
    def export_report(self, filename="outputs/report.csv"):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["Metric", "Value"])
            writer.writerow(["Completion Rate", self.completion_rate()])
            writer.writerow(["Miss Rate", self.miss_rate()])
            writer.writerow(["Profit Efficiency", self.profit_efficiency()])

        print("\nReport exported to CSV:", filename)