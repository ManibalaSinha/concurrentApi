import time#Imports Python's built-in time module. Why: Needed to access high-precision timers (perf_counter) to measure how fast operations run.

from concurrent.futures import ThreadPoolExecutor#Imports the ThreadPoolExecutor class.
#Why: Allows the script to run multiple tasks simultaneously across different threads to simulate concurrent users or requests.

from app.counter import TaskCounter#Imports a custom TaskCounter class from a local module (app/counter.py).
#Why: This is the target object being tested to see how it handles concurrent updates.

TOTAL = 10000# Sets a constant TOTAL to 10000. Why: Defines the total number of times the counter will be incremented during the test

WORKERS = 100#Sets a constant WORKERS to 100.Why: Limits the thread pool to 100 concurrent threads, simulating 100 workers trying to update the counter at the exact same time.

def percentile(values, percentage):#Defines a function that takes a list of numbers (values) and a target percentage (e.g., 95).
#Why: Used later to calculate tail latency (such as the 95th percentile, or p95).

    values = sorted(values)#Creates a sorted copy of the values list from smallest to largest. Why: Finding a percentile requires the data to be ordered.

    index = int((percentage / 100) * len(values))#Calculates the position (index) in the sorted list that corresponds to the requested percentage.
#Why: Finds where the cutoff point lies in the dataset.

    return values[min(index, len(values) - 1)]#Returns the value at that calculated index, using min() to ensure the index never goes past the last item (len(values) - 1).
#Why: Prevents an IndexError if percentage is 100 (which would otherwise calculate an index equal to the length of the list).

def benchmark(strategy):#Defines the main test function taking a strategy parameter (e.g., locking vs. lock-free).
#Why: Allows running the exact same benchmark across different concurrency strategies to compare them.

    counter = TaskCounter(strategy=strategy)#Initializes a new TaskCounter instance configured with the given strategy.
#Why: Creates a fresh counter starting at 0 for each test run.

    latencies = []#Initializes an empty list named latencies. Why: Stores the individual execution time of every single increment operation.

    def update(_):#Defines an inner worker function that accepts one dummy argument (_) and ignores it.
#Why: executor.map() passes an item from range(TOTAL) to the function on every call; _ is a Python convention indicating the value itself isn't needed.

        start = time.perf_counter()# Records the current high-resolution timestamp right before incrementing.Why: Marks the start time of a single increment() call.

        counter.increment()#Calls the method to add 1 to the shared counter.Why: This is the core operation being stress-tested for speed and race conditions.

        elapsed = time.perf_counter() - start# Subtracts the start timestamp from the current timestamp.Calculates the exact duration(latency) in secs that this single increment took.

        latencies.append(elapsed)#Adds the elapsed duration to the latencies list.Collects all individual timings so averages and percentiles can be calculated at the end.

    start = time.perf_counter()#Records a timestamp right before launching the thread pool. Why: Marks the start time of the entire 10,000-request benchmark.

    with ThreadPoolExecutor(max_workers=WORKERS) as executor:#Starts a pool of 100 worker threads using a with block.
#Why: Manages thread creation and ensures all threads are cleanly shut down once the block finishes.

        list(executor.map(update, range(TOTAL)))#Schedules update to run 10,000 times across the 100 threads, wrapped in list().
#Why: executor.map() returns a lazy iterator; wrapping it in list() forces the program to execute all 10,000 tasks and wait until every single one finishes before moving to line 21.

    total_time = time.perf_counter() - start#Calculates the total time elapsed since start var above.Why: Measures the end-to-end duration of the entire benchmark run.

    return {#Begins returning a dictionary summarizing the test metrics. Why: Packages all performance and accuracy results into a structured format.

        "strategy": strategy,#Records the name of the strategy tested. Why: Labels the result so you know which implementation produced these numbers.

        "expected": TOTAL,# Records 10000 as the expected final count. Why: Serves as the baseline for correctness.

        "actual": counter.get_value(),#Fetches and records the counter's actual final value. Checks whether the counter reached 10000 or missed updates due to race conditions.

        "lost_updates": TOTAL - counter.get_value(),#Subtracts the actual count from the expected count.
#Why: Quantifies how many increments were overwritten/lost because of thread-safety bugs (a value of 0 means it is thread-safe).

        "total_seconds": round(total_time, 4),#Rounds the total execution time to 4 decimal places.Why: Shows overall wall-clock duration in a clean, readable format.

        "average_latency_ms": round(#Calculates the mean of all recorded latencies, multiplies by 1000 to convert seconds to milliseconds, and rounds to 4 decimal places.
#Why: Shows how long a typical increment() call waited (including time spent waiting for thread locks).

            sum(latencies) / len(latencies) * 1000, 4        ),
        "p95_latency_ms": round(#Finds the 95th percentile latency, converts it to milliseconds, and rounds to 4 decimal places.
#Why: Reveals worst-case contention delays—meaning 95% of operations finished faster than this number, while the slowest 5% took at least this long.

            percentile(latencies, 95) * 1000, 4        ),
        "throughput": round(TOTAL / total_time, 2)    }#Divides 10000 operations by total_time in seconds, rounds to 2 decimal places, and closes the dictionary.
Why: Measures raw speed in operations per second (higher is better).

if __name__ == "__main__":#Checks whether this Python file is being run directly as the main program (rather than being imported as a module into another file).
#Why: Prevents the benchmark tests from automatically running if someone imports benchmark() into another script to reuse it.

    for strategy in ["lock", "rlock", "semaphore"]:#Starts a loop that iterates through a list of three synchronization primitive names ("lock", "rlock", and "semaphore"), assigning each one to the variable strategy one at a time.
#Why: Automates testing so you don't have to manually copy and paste the test code three separate times to compare how each locking mechanism performs.

        print("\nTesting:", strategy)#Prints a blank line (\n) followed by "Testing:" and the name of the current strategy being tested (e.g., Testing: lock).
#Why: Visually separates the console output for each strategy so the results are easy to read.

        result = benchmark(strategy)#Calls the benchmark function (defined earlier in your file), passes the current strategy string into it, and stores the returned dictionary of metrics (like lost_updates, total_seconds, throughput) in result.
#Why: Executes the actual multi-threaded test for that specific lock type and captures all its performance data in one place.

        for key, value in result.items():#Loops through every key-value pair inside the result dictionary.
#Why: Unpacks each metric name (key) and its calculated number (value) so they can be formatted individually instead of printing as one long, messy dictionary line.

            print(f"{key}: {value}")#Uses an f-string to print each metric name and its value on its own clean line (e.g., throughput: 45210.55).
#Why: Formats the final benchmark report into a clean, human-readable list under each strategy header.

