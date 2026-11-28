from concurrent.futures import ThreadPoolExecutor#Imports Python's built-in tool for running tasks concurrently across multiple threads.
#Why: Needed to simulate multiple users or background workers accessing the counter at the exact same time.

from app.counter import task_counter#Imports the task_counter object from your application's counter module.Why: Brings in the actual counter instance that you want to test.

def test_concurrent_updates():#Defines a test function named test_concurrent_updates (a naming convention recognized by testing frameworks like pytest).
#Why: Groups the logic that tests whether the counter handles simultaneous updates without losing counts (race conditions).

    task_counter.reset()#Resets the counter's internal value back to zero.Why: Guarantees a clean starting state so previous tests or leftover data don't skew the result.

    total = 1000#Sets a variable total to 1000.Why: Defines how many total increments will be performed, making it easy to reuse the number and keep the code readable.

    with ThreadPoolExecutor(max_workers=20) as executor:#Opens a pool of 20 worker threads and ensures they close cleanly once the block finishes.
#Why: Allows 20 threads to execute tasks simultaneously to stress-test the counter.

        list(executor.map(
            lambda _: task_counter.increment(),
            range(total)))#Schedules task_counter.increment() to run 1,000 times (range(total)) across the 20 threads. Wrapping it in list(...) forces Python to execute all tasks immediately rather than waiting.
Why: executor.map is lazy—without list(), the code wouldn't actually wait for all 1,000 increments to finish before moving to the next line. The lambda _: ignores the loop number (0 to 999) because increment() doesn't take any arguments.

    assert task_counter.get_value() == total#Checks if the final counter value equals 1000; if not, the test fails with an error.
#Why: Proves the counter is thread-safe. If two threads overwrote each other's updates, the final number would be less than 1,000.

def test_reset():# Defines a second independent test function for the reset method. Why: Keeps tests modular so each behavior is verified on its own.

    task_counter.reset()#Calls the reset() method on the counter. Why: Triggers the behavior being tested.

    assert task_counter.get_value() == 0#Verifies that the counter's value is now 0.Why: Confirms that calling reset() reliably clears the counter.

