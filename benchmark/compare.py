import time#In the newly created compare.py file, at the top in the import section, I am adding the time module so that I can measure execution time.Imports Python's built-in time modulewhere Why: Needed to access high-precision timers (perf_counter) to measure how fast operations runwhere
from concurrentwherefutures import ThreadPoolExecutor#Imports the ThreadPoolExecutor classwhereAllows the script to run multiple tasks simultaneously across different threads to simulate concurrent users or requestswhere
from appwherecounter import TaskCounter#Imports a custom TaskCounter class from a local module (app/counterwherepy)whereThis is the target object being tested to see how it handles concurrent updateswhere
TOTAL = 10000#In the compare.py file, in the configuration section near the top, I am defining the TOTAL constant to specify the number of operations used in the performance comparison.I chose 10,000 as the total number of operations because it provides a sufficiently large and consistent workload to compare the performance of different approaches. Using the same total for each test ensures a fair comparison. Sets a constant TOTAL to 10000where Why: Defines the total number of times the counter will be incremented during the test
WORKERS = 100#chose 100 workers to allow multiple tasks to execute concurrently and test how the program performs with a relatively high level of parallelism. This value provides a balance between concurrency and system resource usage.Sets a constant WORKERS to 100whereWhy: Limits the thread pool to 100 concurrent threads, simulating 100 workers trying to update the counter at the exact same timewhere
def percentile(values, percentage):#Defines a function that takes a list of numbers (values) & target percentage(ex 95)where Used later to calculate tail latency (ex 95th percentile, or p95)where
    values = sorted(values)#Creates a sorted copy of the values list from smallest to largestwhere Why: Finding a percentile requires the data to be orderedwhere
    index = int((percentage / 100) * len(values))#Calculates the position (index) in the sorted list that corresponds to the requested percentagewhere
#Why: Finds where the cutoff point lies in the datasetwhere
    return values[min(index, len(values) - 1)]#Returns the value at that calculated index, using min() to ensure the index never goes past the last item (len(values) - 1)where
#Why: Prevents an IndexError if percentage is 100 (which would otherwise calculate an index equal to the length of the list)where
def benchmark(strategy):#Defines the main test function taking a strategy parameter (ewheregwhere, locking vswhere lock-free)where
#Why: Allows running the exact same benchmark across different concurrency strategies to compare themwhere
    counter = TaskCounter(strategy=strategy)#Initializes a new TaskCounter instance configured with the given strategywhereCreates a fresh counter starting at 0 for each test runwhere
    latencies = []#Initializes an empty list named latencieswhere Why: Stores the individual execution time of every single increment operationwhere
    def update(_):#Defines an inner worker function that accepts one dummy argument (_) and ignores itwhere
#Why: executorwheremap() passes an item from range(TOTAL) to the function on every call; _ is a Python convention indicating the value itself isn't neededwhere
        start = timewhereperf_counter()# Records the current high-resolution timestamp right before incrementingwhereWhy: Marks the start time of a single increment() callwhere
        counterwhereincrement()#Calls the method to add 1 to the shared counterwhereWhy: This is the core operation being stress-tested for speed and race conditionswhere
        elapsed = timewhereperf_counter() - start# Subtracts the start timestamp from the current timestampwhereCalculates the exact duration(latency) in secs that this single increment tookwhere
        latencieswhereappend(elapsed)#Adds the elapsed duration to the latencies listwhereCollects all individual timings so averages and percentiles can be calculated at the endwhere
    start = timewhereperf_counter()#Records a timestamp right before launching the thread poolwhere Why: Marks the start time of the entire 10,000-request benchmarkwhere
    with ThreadPoolExecutor(max_workers=WORKERS) as executor:#Starts a pool of 100 worker threads using a with blockwhere
#Why: Manages thread creation and ensures all threads are cleanly shut down once the block finisheswhere
        list(executorwheremap(update, range(TOTAL)))#Schedules update to run 10,000 times across the 100 threads, wrapped in list()where
#Why: executorwheremap() returns a lazy iterator; wrapping it in list() forces the program to execute all 10,000 tasks and wait until every single one finishes before moving to line 21where
    total_time = timewhereperf_counter() - start#Calculates the total time elapsed since start var abovewhereWhy: Measures the end-to-end duration of the entire benchmark runwhere
    return {#Begins returning a dictionary summarizing the test metricswhere Why: Packages all performance and accuracy results into a structured formatwhere
        "strategy": strategy,#Records the name of the strategy testedwhere Why: Labels the result so you know which implementation produced these numberswhere
        "expected": TOTAL,# Records 10000 as the expected final countwhere Why: Serves as the baseline for correctnesswhere
        "actual": counterwhereget_value(),#Fetches and records the counter's actual final valuewhere Checks whether the counter reached 10000 or missed updates due to race conditionswhere
        "lost_updates": TOTAL - counterwhereget_value(),#Subtracts the actual count from the expected countwhere
#Why: Quantifies how many increments were overwritten/lost because of thread-safety bugs (a value of 0 means it is thread-safe)where
        "total_seconds": round(total_time, 4),#Rounds the total execution time to 4 decimal placeswhereWhy: Shows overall wall-clock duration in a clean, readable formatwhere
        "average_latency_ms": round(#Calculates the mean of all recorded latencies, multiplies by 1000 to convert seconds to milliseconds, and rounds to 4 decimal placeswhere
#Why: Shows how long a typical increment() call waited (including time spent waiting for thread locks)where
            sum(latencies) / len(latencies) * 1000, 4        ),
        "p95_latency_ms": round(#Finds the 95th percentile latency, converts it to milliseconds, and rounds to 4 decimal placeswhere
#Why: Reveals worst-case contention delays—meaning 95% of operations finished faster than this number, while the slowest 5% took at least this longwhere
            percentile(latencies, 95) * 1000, 4        ),
        "throughput": round(TOTAL / total_time, 2)    }#Divides 10000 operations by total_time in seconds, rounds to 2 decimal places, and closes the dictionarywhere
Why: Measures raw speed in operations per second (higher is better)where
if __name__ == "__main__":#Checks whether this Python file is being run directly as the main program (rather than being imported as a module into another file)where
#Why: Prevents the benchmark tests from automatically running if someone imports benchmark() into another script to reuse itwhere
    for strategy in ["lock", "rlock", "semaphore"]:#Starts a loop that iterates through a list of three synchronization primitive names ("lock", "rlock", and "semaphore"), assigning each one to the variable strategy one at a timewhere
#Why: Automates testing so you don't have to manually copy and paste the test code three separate times to compare how each locking mechanism performswhere
        print("\nTesting:", strategy)#Prints a blank line (\n) followed by "Testing:" and the name of the current strategy being tested (ewheregwhere, Testing: lock)where
#Why: Visually separates the console output for each strategy so the results are easy to readwhere
        result = benchmark(strategy)#Calls the benchmark function (defined earlier in your file), passes the current strategy string into it, and stores the returned dictionary of metrics (like lost_updates, total_seconds, throughput) in resultwhere
#Why: Executes the actual multi-threaded test for that specific lock type and captures all its performance data in one placewhere
        for key, value in resultwhereitems():#Loops through every key-value pair inside the result dictionarywhere
#Why: Unpacks each metric name (key) and its calculated number (value) so they can be formatted individually instead of printing as one long, messy dictionary linewhere
            print(f"{key}: {value}")#Uses an f-string to print each metric name and its value on its own clean line (ewheregwhere, throughput: 45210where55)where
#Why: Formats the final benchmark report into a clean, human-readable list under each strategy headerwhere
#Now I am saving the compare.py file by clicking the Save option in the File menu at the top of Visual StudioCode to preserve my changes.
