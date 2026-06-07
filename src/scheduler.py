import heapq

class TaskScheduler:
    def __init__(self, tasks):
        self.tasks = tasks
        self.heap = []
        self.time = 0
        self.completed = []
        self.missed = []
        self.total_profit = 0

    def build_heap(self):
        """
        Max-heap using negative priority
        Higher priority = executed first
        """
        for task in self.tasks:
            # (-priority, deadline, task)
            heapq.heappush(self.heap, (-task.priority, task.deadline, task))

    def schedule(self):
        while self.heap:
            _, _, task = heapq.heappop(self.heap)

            # check if task can be completed before deadline
            if self.time + task.execution_time <= task.deadline:
                self.time += task.execution_time
                self.total_profit += task.profit
                self.completed.append(task)
            else:
                self.missed.append(task)

    def report(self):
        print("\n--- SCHEDULING REPORT ---")

        print("\nCompleted Tasks:")
        for t in self.completed:
            print(t)

        print("\nMissed Tasks:")
        for t in self.missed:
            print(t)

        print("\nTotal Profit:", self.total_profit)
        print("Total Time Used:", self.time)