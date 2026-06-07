class TaskValidator:

    @staticmethod
    def validate(tasks):
        """
        Validate tasks before scheduling.
        Returns:
            valid_tasks
            invalid_tasks
        """

        valid_tasks = []
        invalid_tasks = []

        seen_names = set()

        for task in tasks:

            errors = []

            if task.name in seen_names:
                errors.append("Duplicate task name")

            if task.priority < 1:
                errors.append("Priority must be >= 1")

            if task.deadline <= 0:
                errors.append("Deadline must be > 0")

            if task.execution_time <= 0:
                errors.append("Execution time must be > 0")

            if task.profit < 0:
                errors.append("Profit cannot be negative")

            if errors:
                invalid_tasks.append(
                    {
                        "task": task,
                        "errors": errors
                    }
                )
            else:
                valid_tasks.append(task)
                seen_names.add(task.name)

        return valid_tasks, invalid_tasks