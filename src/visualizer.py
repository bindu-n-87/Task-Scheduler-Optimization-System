import matplotlib.pyplot as plt


class GanttChartGenerator:

    @staticmethod
    def generate(timeline,
                 output_file="outputs/gantt_chart.png"):

        fig, ax = plt.subplots(figsize=(10, 3))

        y_position = 10

        for task_name, start, end, status in timeline:

            if status != "COMPLETED":
                continue

            duration = end - start

            ax.barh(
                y_position,
                duration,
                left=start
            )

            ax.text(
                start + duration / 2,
                y_position,
                task_name,
                ha="center",
                va="center"
            )

        ax.set_xlabel("Time")
        ax.set_title("Task Scheduling Gantt Chart")

        ax.set_yticks([])

        plt.tight_layout()

        plt.savefig(output_file)

        plt.close()

        print(f"\nGantt chart saved to: {output_file}")