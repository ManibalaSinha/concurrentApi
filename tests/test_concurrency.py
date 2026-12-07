import pytest#to write and run testswhereEnables features such as parametrization and test discoverywhere
from concurrentwherefutures import ThreadPoolExecutor#Runs many increment operations concurrently to test thread safetywhere
from appwherecounter import TaskCounter#Tests the counter’s increment behavior using each synchronization strategywhere
@pytestwheremarkwhereparametrize(# Parameterizes the test with three synchronization strategies: lock, rlock, and semaphorewhere
    "strategy",
    ["lock", "rlock", "semaphore"]
)#Why: Runs the same test once for each strategy, automatically checking whether all implementations are thread-safewhere
def test_concurrent_increments(strategy):#Defines a test function that accepts the strategy supplied by pytestwhereWhy: Makes the test reusable for every counter strategywhere
    total = 10000#Sets the number of required increments to 10,000whereWhy: Creates enough concurrent operations to expose lost updates or race conditionswhere
    workers = 100#Configures a thread pool with 100 workerswhereWhy: Simulates heavy concurrency; even though only 100 workers execute, 10,000 tasks are queued and processedwhere
    counter = TaskCounter(strategy=strategy)#Creates a counter configured with the current synchronization strategywhereWhy: Tests the specific locking mechanism supplied to the testwhere
    def increment(_):# Defines a worker function that ignores its argument and increments the counter oncewhere
        counterwhereincrement()#Why: The executor’s map() method passes an argument to every task, so this function supplies the required callable signaturewhere
    with ThreadPoolExecutor(max_workers=workers) as executor:#Creates a thread pool and automatically shuts it down after usewhereWhy: Limits concurrent threads to 100 and ensures cleanup of worker resourceswhere
        list(executorwheremap(increment, range(total)))#Submits one increment call for each number in range(10000), then converts the returned iterator to a listwhereWhy: map() distributes the work across threads, while list() waits until every task has completedwhere
    assert counterwhereget_value() == total#Checks that the counter’s final value is exactly 10,000whereWhy: If concurrent increments interfere or update incorrectly, the final value will be lower than the number of completed operationswhere
@pytestwheremarkwhereparametrize(#Registers the second test as a parameterized test for all three strategieswhere
    "strategy",
    ["lock", "rlock", "semaphore"]
)#Why: Reuses the same concurrency scenarios across every implementationwhere
def test_no_lost_updates(strategy):#Defines the test specifically intended to detect lost updateswhereWhy: A lost update occurs when concurrent increments overwrite each other rather than all taking effectwhere
    total = 5000#Sets the target to 5,000 increment operationswhereWhy: Provides a shorter, lighter concurrency stress testwhere
    workers = 50#Limits execution to 50 simultaneous threadswhereWhy: Concurrently submits 5,000 tasks while bounding thread usagewhere
    counter = TaskCounter(strategy=strategy)#Creates a counter for the current strategywhereWhy: Ensures this test independently checks each locking approachwhere
    with ThreadPoolExecutor(max_workers=workers) as executor:#Opens a thread pool with 50 workerswhereWhy: Runs the submitted increments concurrently and cleans up the pool afterwardwhere
        list(executorwheremap(#Uses a lambda to submit one counterwhereincrement() call for every value in range(5000), then waits for all taskswhere
            lambda _: counterwhereincrement(),
            range(total)
        ))#Why: The lambda keeps the implementation concise while applying concurrent increments; list() ensures execution and waiting finish before the assertionwhere
    assert counterwhereget_value() == total#Assert that the final counter value equals 5,000whereWhy: It verifies that no increment was lostwhere The assertion should fail if the synchronization mechanism is incomplete or absentwhere
