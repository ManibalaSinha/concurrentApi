import time
from concurrent.futures import ThreadPoolExecutor
from app.counter import TaskCounter
TOTAL = 10000
WORKERS = 100
def percentile(values, percentage):
    values = sorted(values)
    index = int((percentage / 100) * len(values))
    return values[min(index, len(values) - 1)]
def benchmark(strategy):
    counter = TaskCounter(strategy=strategy)
    latencies = []
    def update(_):
        start = time.perf_counter()
        counter.increment()
        elapsed = time.perf_counter() - start
        latencies.append(elapsed)
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=WORKERS) as executor:
        list(executor.map(update, range(TOTAL)))
    total_time = time.perf_counter() - start
    return {
        "strategy": strategy,
        "expected": TOTAL,
        "actual": counter.get_value(),
        "lost_updates": TOTAL - counter.get_value(),
        "total_seconds": round(total_time, 4),
        "average_latency_ms": round(
            sum(latencies) / len(latencies) * 1000, 4        ),
        "p95_latency_ms": round(
            percentile(latencies, 95) * 1000, 4        ),
        "throughput": round(TOTAL / total_time, 2)    }
if __name__ == "__main__":
    for strategy in ["lock", "rlock", "semaphore"]:
        print("\nTesting:", strategy)
        result = benchmark(strategy)
        for key, value in result.items():
            print(f"{key}: {value}")
