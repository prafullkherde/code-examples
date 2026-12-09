import threading
import time
from typing import List

def worker(thread_id: int, results: List[int], lock: threading.Lock) -> None:
    """Simulate work by sleeping, then store the thread_id.

    Args:
        thread_id: Identifier for the thread.
        results: Shared list where the result will be appended.
        lock: A lock to protect concurrent writes to ``results``.
    """
    # Simulate I/O‑bound work
    time.sleep(0.1)
    with lock:
        results.append(thread_id)
    print(f"Thread {thread_id} finished")

def run_threads(num_threads: int = 3) -> List[int]:
    """Create *num_threads* threads, wait for them, and return their IDs.

    The returned list reflects the order in which threads appended their IDs.
    """
    results: List[int] = []
    lock = threading.Lock()
    threads: List[threading.Thread] = []

    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(i, results, lock), daemon=False)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"All threads completed: {results}")
    return results

if __name__ == "__main__":
    run_threads()
