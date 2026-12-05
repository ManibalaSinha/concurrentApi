import threading
class TaskCounter:
    def __init__(self, strategy="lock"):
        self.counter = 0
        self.processed_requests = set()
        self.lock = None

        self.set_strategy(strategy)

    def set_strategy(self, strategy):
        allowed = ["lock", "rlock", "semaphore"]

        if strategy not in allowed:
            raise ValueError("Invalid synchronization strategy")

        locks = {
            "lock": threading.Lock,
            "rlock": threading.RLock,
            "semaphore": lambda: threading.Semaphore(1),
        }

        # Save the strategy and create its synchronization primitive
        new_lock = locks[strategy]()

        self.strategy = strategy
        self.lock = new_lock

    def reset(self):
        with self.lock:
            self.counter = 0
            self.processed_requests.clear()
            return self.counter

    def increment(self):
        with self.lock:
            self.counter += 1
            return self.counter

    def increment_once(self, request_id):
        with self.lock:
            if request_id in self.processed_requests:
                return self.counter, False

            self.counter += 1
            self.processed_requests.add(request_id)

            return self.counter, True

    def get_value(self):
        with self.lock:
            return self.counter

task_counter = TaskCounter()
