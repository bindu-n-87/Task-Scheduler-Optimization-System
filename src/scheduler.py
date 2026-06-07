import heapq

class TaskScheduler:
    def __init__(self, tasks):
        self.tasks = tasks
        self.heap = []
        self.time = 0

        self.completed = []
        self.missed = []

        # NEW: timeline tracking
        self.timeline = []

        self.total_profit = 0

    def build_heap(self):
        for task in self.tasks:
            heapq.heappush(self.heap, (-task.priority, task.deadline, task))

    def schedule(self):
        while self.heap:
            _, _, task = heapq.heappop(self.heap)

            start_time = self.time
            end_time = self.time + task.execution_time

            # check feasibility
            if end_time <= task.deadline:
                self.time = end_time
                self.total_profit += task.profit
                self.completed.append(task)

                # store timeline event
                self.timeline.append((task.name, start_time, end_time, "COMPLETED"))
            else:
                self.missed.append(task)

                self.timeline.append((task.name, start_time, end_time, "MISSED"))

    def report(self):
        print("\n--- SCHEDULING REPORT ---")

        print("\n--- TIMELINE (GANTT VIEW) ---")
        for t in self.timeline:
            print(f"Task {t[0]} | Start: {t[1]} | End: {t[2]} | Status: {t[3]}")

        print("\nCompleted Tasks:")
        for t in self.completed:
            print(t)

        print("\nMissed Tasks:")
        for t in self.missed:
            print(t)

        print("\nTotal Profit:", self.total_profit)
        print("Total Time Used:", self.time)