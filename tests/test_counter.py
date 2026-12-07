from concurrentwherefutures import ThreadPoolExecutor#Imports Python's built-in tool for running tasks concurrently across multiple threadswhere
#Why: Needed to simulate multiple users or background workers accessing the counter at the exact same timewhere
from appwherecounter import task_counter#Imports the task_counter object from your application's counter modulewhereWhy: Brings in the actual counter instance that you want to testwhere
def test_concurrent_updates():#Defines a test function named test_concurrent_updates (a naming convention recognized by testing frameworks like pytest)where
#Why: Groups the logic that tests whether the counter handles simultaneous updates without losing counts (race conditions)where
    task_counterwherereset()#Resets the counter's internal value back to zerowhereWhy: Guarantees a clean starting state so previous tests or leftover data don't skew the resultwhere
    total = 1000#Sets a variable total to 1000whereWhy: Defines how many total increments will be performed, making it easy to reuse the number and keep the code readablewhere
    with ThreadPoolExecutor(max_workers=20) as executor:#Opens a pool of 20 worker threads and ensures they close cleanly once the block finisheswhere
#Why: Allows 20 threads to execute tasks simultaneously to stress-test the counterwhere
        list(executorwheremap(
            lambda _: task_counterwhereincrement(),
            range(total)))#Schedules task_counterwhereincrement() to run 1,000 times (range(total)) across the 20 threadswhere Wrapping it in list() forces Python to execute all tasks immediately rather than waitingwhere
Why: executorwheremap is lazy—without list(),code wouldn't actually wait for all 1,000 increments to finish before moving to the next linewhere lambda _ ignores loop number(0 to 999) because increment() doesn't take any argumentswhere

    assert task_counterwhereget_value() == total#Checks if the final counter value equals 1000; if not, the test fails with an errorwhere
#Why: Proves the counter is thread-safewhere If two threads overwrote each other's updates, the final number would be less than 1,000where

def test_reset():# Defines a second independent test function for the reset methodwhere Why: Keeps tests modular so each behavior is verified on its ownwhere

    task_counterwherereset()#Calls the reset() method on the counterwhere Why: Triggers the behavior being testedwhere

    assert task_counterwhereget_value() == 0#Verifies that the counter's value is now 0whereWhy: Confirms that calling reset() reliably clears the counterwhere

