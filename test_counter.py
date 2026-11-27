from concurrent.futures import ThreadPoolExecutor
from app.counter import task_counter
def test_concurrent_updates():
    task_counter.reset()
    total = 1000
    with ThreadPoolExecutor(max_workers=20) as executor:
        list(executor.map(
            lambda _: task_counter.increment(),
            range(total)        ))
    assert task_counter.get_value() == total
def test_reset():
    task_counter.reset()
    assert task_counter.get_value() == 0
