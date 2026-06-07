class Task:
    def __init__(self, name, priority, deadline, execution_time, profit):
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.execution_time = execution_time
        self.profit = profit

    def __repr__(self):
        return f"{self.name}(P:{self.priority}, D:{self.deadline}, T:{self.execution_time}, Profit:{self.profit})"