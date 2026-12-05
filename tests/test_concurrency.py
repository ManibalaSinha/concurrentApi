import pytest#to write and run tests.Enables features such as parametrization and test discovery.
from concurrent.futures import ThreadPoolExecutor#Runs many increment operations concurrently to test thread safety.
from app.counter import TaskCounter#Tests the counter’s increment behavior using each synchronization strategy.
@pytest.mark.parametrize(# Parameterizes the test with three synchronization strategies: lock, rlock, and semaphore.
    "strategy",
    ["lock", "rlock", "semaphore"]
)#Why: Runs the same test once for each strategy, automatically checking whether all implementations are thread-safe.
def test_concurrent_increments(strategy):#Defines a test function that accepts the strategy supplied by pytest.Why: Makes the test reusable for every counter strategy.
    total = 10000#Sets the number of required increments to 10,000.Why: Creates enough concurrent operations to expose lost updates or race conditions.
    workers = 100#Configures a thread pool with 100 workers.Why: Simulates heavy concurrency; even though only 100 workers execute, 10,000 tasks are queued and processed.
    counter = TaskCounter(strategy=strategy)#Creates a counter configured with the current synchronization strategy.Why: Tests the specific locking mechanism supplied to the test.
    def increment(_):# Defines a worker function that ignores its argument and increments the counter once.
        counter.increment()#Why: The executor’s map() method passes an argument to every task, so this function supplies the required callable signature.
    with ThreadPoolExecutor(max_workers=workers) as executor:#Creates a thread pool and automatically shuts it down after use.Why: Limits concurrent threads to 100 and ensures cleanup of worker resources.
        list(executor.map(increment, range(total)))#Submits one increment call for each number in range(10000), then converts the returned iterator to a list.Why: map() distributes the work across threads, while list() waits until every task has completed.
    assert counter.get_value() == total#Checks that the counter’s final value is exactly 10,000.Why: If concurrent increments interfere or update incorrectly, the final value will be lower than the number of completed operations.
@pytest.mark.parametrize(#Registers the second test as a parameterized test for all three strategies.
    "strategy",
    ["lock", "rlock", "semaphore"]
)#Why: Reuses the same concurrency scenarios across every implementation.
def test_no_lost_updates(strategy):#Defines the test specifically intended to detect lost updates.Why: A lost update occurs when concurrent increments overwrite each other rather than all taking effect.
    total = 5000#Sets the target to 5,000 increment operations.Why: Provides a shorter, lighter concurrency stress test.
    workers = 50#Limits execution to 50 simultaneous threads.Why: Concurrently submits 5,000 tasks while bounding thread usage.
    counter = TaskCounter(strategy=strategy)#Creates a counter for the current strategy.Why: Ensures this test independently checks each locking approach.
    with ThreadPoolExecutor(max_workers=workers) as executor:#Opens a thread pool with 50 workers.Why: Runs the submitted increments concurrently and cleans up the pool afterward.
        list(executor.map(#Uses a lambda to submit one counter.increment() call for every value in range(5000), then waits for all tasks.
            lambda _: counter.increment(),
            range(total)
        ))#Why: The lambda keeps the implementation concise while applying concurrent increments; list() ensures execution and waiting finish before the assertion.
    assert counter.get_value() == total#Assert that the final counter value equals 5,000.Why: It verifies that no increment was lost. The assertion should fail if the synchronization mechanism is incomplete or absent.
