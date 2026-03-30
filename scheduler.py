class SchedulerAgent:
    PRIORITY_MAP = {
        "high": 0,
        "medium": 1,
        "low": 2,
    }

    def __init__(self, strategy="fcfs"):
        self.strategy = strategy

    def select_next_patient(self, waiting_queue):
        if not waiting_queue:
            return None

        if self.strategy == "fcfs":
            return waiting_queue.pop(0)

        if self.strategy == "priority":
            best_index = min(
                range(len(waiting_queue)),
                key=lambda i: (
                    self.PRIORITY_MAP[waiting_queue[i].priority],
                    waiting_queue[i].arrival_time,
                ),
            )
            return waiting_queue.pop(best_index)

        raise ValueError(f"Unknown strategy: {self.strategy}")