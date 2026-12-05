import pytest#to write and run tests.Enables features such as parametrization and test discovery.
from concurrent.futures import ThreadPoolExecutor#
from app.counter import TaskCounter
@pytest.mark.parametrize(
    "strategy",
    ["lock", "rlock", "semaphore"]
)
def test_concurrent_increments(strategy):
    total = 10000
    workers = 100
    counter = TaskCounter(strategy=strategy)
    def increment(_):
        counter.increment()
    with ThreadPoolExecutor(max_workers=workers) as executor:
        list(executor.map(increment, range(total)))
    assert counter.get_value() == total
@pytest.mark.parametrize(
    "strategy",
    ["lock", "rlock", "semaphore"]
)
def test_no_lost_updates(strategy):
    total = 5000
    workers = 50
    counter = TaskCounter(strategy=strategy)
    with ThreadPoolExecutor(max_workers=workers) as executor:
        list(executor.map(
            lambda _: counter.increment(),
            range(total)
        ))
    assert counter.get_value() == total
