# Python Concurrency – Complete Interview Preparation Notes

**Target:** Senior Python Developer (10 Years Experience)

---

## Table of Contents

1. [Concurrency vs Parallelism](#1-concurrency-vs-parallelism)
2. [Multithreading](#2-multithreading)
3. [Python GIL](#3-python-gil)
4. [Multiprocessing](#4-multiprocessing)
5. [Asyncio](#5-asyncio)
6. [Multithreading vs Multiprocessing vs Asyncio](#6-multithreading-vs-multiprocessing-vs-asyncio)
7. [Combining All Three](#7-combining-all-three)
8. [Advanced Concepts for Senior Developers](#8-advanced-concepts-for-senior-developers)
9. [Thirty Senior-Level Interview Questions](#9-thirty-senior-level-interview-questions)
10. [Coding Interview Problems](#10-coding-interview-problems)
11. [Quick Revision Cheat Sheet](#11-quick-revision-cheat-sheet)
12. [Seven-Day Study Plan](#12-seven-day-study-plan)
13. [Official Python Resources](#13-official-python-resources)

---

## 1. Concurrency vs Parallelism

### Concurrency
Concurrency means managing multiple tasks during overlapping periods.

**Example:**
* Task A waits for an API response.
* Task B executes a database query.
* Task C reads a file.

The system switches between tasks while they wait.

### Parallelism
Parallelism means executing multiple tasks simultaneously, typically using multiple CPU cores.

| Concurrency | Parallelism |
| :--- | :--- |
| Multiple tasks make progress | Multiple tasks execute simultaneously |
| Can use one CPU core | Requires multiple execution resources |
| Focuses on responsiveness | Focuses on computation speed |
| **Asyncio** | **Multiprocessing** |

---

## 2. Multithreading

### What is multithreading?
Multithreading allows multiple threads to execute inside one process.

**Threads share:**
* Global variables
* Heap memory
* Objects
* Process resources

**Each thread has its own:**
* Stack
* Execution state
* Program counter

### When to use multithreading?
Best for I/O-bound operations:
* REST API calls
* Database queries
* File operations
* Network communication
* External service calls

### Example

```python
import threading
import time

def download_file(file_id):
    print(f"Downloading {file_id}")
    time.sleep(2)
    print(f"Completed {file_id}")

threads = []

for i in range(5):
    t = threading.Thread(
        target=download_file,
        args=(i,)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All downloads completed")
```

### ThreadPoolExecutor
Recommended for managing a pool of threads.

```python
from concurrent.futures import ThreadPoolExecutor

def process(number):
    return number * number

with ThreadPoolExecutor(max_workers=5) as executor:
    results = executor.map(process, range(10))

    print(list(results))
```

### Thread synchronization

| Concept | Purpose |
| :--- | :--- |
| **Lock** | Mutual exclusion |
| **RLock** | Reentrant locking |
| **Semaphore** | Limits concurrent access |
| **Event** | Thread signaling |
| **Condition** | Conditional synchronization |
| **Queue** | Thread-safe communication |
| **join()** | Waits for thread completion |

### Race condition
A race condition occurs when multiple threads access shared state and the outcome depends on execution order.

**Solution:** Use appropriate synchronization.

```python
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter

    for _ in range(100000):
        with lock:
            counter += 1
```

---

## 3. Python GIL

GIL stands for **Global Interpreter Lock**.

In conventional GIL-enabled CPython, only one thread at a time executes Python bytecode within a given interpreter.

### Why does the GIL matter?
* For CPU-intensive Python code, multithreading generally does not provide parallel execution of Python bytecode.
* For I/O operations, threads can release the GIL while waiting, allowing other threads to execute.

### Important interview points
* GIL affects traditional CPython builds.
* Multithreading remains useful for I/O.
* Multiprocessing can provide CPU parallelism.
* Native extensions can release the GIL.
* Python 3.13 introduced optional free-threaded CPython builds.
* Free-threaded Python allows parallel Python thread execution, subject to extension compatibility and performance considerations.

> Never say that Python threads can never execute in parallel. Specify the interpreter configuration.

---

## 4. Multiprocessing

### What is multiprocessing?
Multiprocessing uses multiple independent processes.

**Each process has:**
* Its own Python interpreter.
* Its own memory space.
* Its own process identifier.

### When to use multiprocessing?
Best for CPU-intensive workloads:
* Image processing
* Video processing
* Mathematical calculations
* Large data transformations
* CPU-intensive parsing
* Simulations

### Example

```python
from multiprocessing import Process
import os

def calculate(number):
    result = sum(i * i for i in range(number))
    print(os.getpid(), result)

if __name__ == "__main__":

    processes = []

    for _ in range(4):
        p = Process(
            target=calculate,
            args=(1000000,)
        )

        processes.append(p)
        p.start()

    for p in processes:
        p.join()
```

### ProcessPoolExecutor

```python
from concurrent.futures import ProcessPoolExecutor

def calculate_square(number):
    return number * number

if __name__ == "__main__":

    numbers = [10, 20, 30, 40, 50]

    with ProcessPoolExecutor(max_workers=4) as executor:
        results = executor.map(
            calculate_square,
            numbers
        )

        print(list(results))
```

### Inter-process communication
Processes communicate through:
* Queue
* Pipe
* Shared memory
* Manager objects
* Files
* Sockets

### Pickling
Pickling converts Python objects into byte streams.

Multiprocessing often uses serialization to transfer arguments and results.

Not every Python object is picklable.

Examples of problematic objects include ordinary lambda functions and many objects holding open resources.

---

## 5. Asyncio

### What is asyncio?
Asyncio is Python's asynchronous programming framework.

**Important concepts:**
* Event loop
* Coroutines
* Tasks
* Futures
* `async`
* `await`

Asyncio generally manages many concurrent tasks using one event loop in one thread.

### Example

```python
import asyncio

async def api_call(name):
    print(f"Starting {name}")

    await asyncio.sleep(3)

    print(f"Completed {name}")

async def main():

    await asyncio.gather(
        api_call("API 1"),
        api_call("API 2"),
        api_call("API 3")
    )

asyncio.run(main())
```

The three operations complete in approximately three seconds rather than nine seconds.

### `async`
Defines a coroutine function.

```python
async def get_data():
    return "Hello"
```

Calling it creates a coroutine object.

### `await`
Suspends the current coroutine until an awaitable completes.

```python
async def main():
    result = await get_data()
    print(result)
```

### Coroutine vs Task
* **Coroutine:** Represents asynchronous computation.
* **Task:** Wraps a coroutine and schedules it on an event loop.

### `create_task()`

```python
task = asyncio.create_task(worker())
result = await task
```

Schedules a coroutine to run concurrently.

### `gather()`

```python
results = await asyncio.gather(
    fetch_data(1),
    fetch_data(2),
    fetch_data(3)
)
```

Coordinates multiple awaitables and collects their results.

### Semaphore
Limits the number of concurrent operations.

```python
import asyncio

semaphore = asyncio.Semaphore(10)

async def call_api(id):

    async with semaphore:
        await asyncio.sleep(2)
        return id

async def main():

    tasks = [
        call_api(i)
        for i in range(100)
    ]

    results = await asyncio.gather(*tasks)

    print(results)

asyncio.run(main())
```

Only 10 tasks can enter the protected section simultaneously.

### `wait_for()`
Implements timeouts.

```python
import asyncio

async def slow_operation():
    await asyncio.sleep(10)

async def main():

    try:
        await asyncio.wait_for(
            slow_operation(),
            timeout=3
        )

    except asyncio.TimeoutError:
        print("Operation timed out")

asyncio.run(main())
```

### Important: Blocking code inside asyncio

**Incorrect:**

```python
async def worker():
    time.sleep(5)
```

This blocks the event loop.

**Correct:**

```python
async def worker():
    await asyncio.sleep(5)
```

For blocking I/O:

```python
result = await asyncio.to_thread(
    blocking_function
)
```

For CPU-intensive Python calculations, consider a process pool.

### TaskGroup
Available from Python 3.11.

```python
import asyncio

async def worker(name):
    await asyncio.sleep(2)
    print(name)

async def main():

    async with asyncio.TaskGroup() as group:

        group.create_task(worker("Task 1"))
        group.create_task(worker("Task 2"))
        group.create_task(worker("Task 3"))

asyncio.run(main())
```

`TaskGroup` provides structured concurrency and coordinated task lifecycle management.

---

## 6. Multithreading vs Multiprocessing vs Asyncio

| Feature | Multithreading | Multiprocessing | Asyncio |
| :--- | :--- | :--- | :--- |
| **Execution unit** | Thread | Process | Coroutine |
| **Memory** | Shared | Separate | Usually shared |
| **GIL** | Affects traditional CPython | Separate interpreters | Does not remove GIL |
| **CPU parallelism** | Limited by GIL for Python bytecode | Yes | No in one event loop |
| **I/O concurrency** | Good | Possible | Excellent |
| **Context switching** | OS-managed | OS-managed | Event-loop-managed |
| **Startup overhead** | Low | Higher | Low |
| **Best use case** | Blocking I/O | CPU-intensive | High I/O concurrency |

### Which one should you choose?

| Scenario | Recommended |
| :--- | :--- |
| 100 REST API calls | Asyncio |
| Blocking HTTP library | Multithreading |
| Large Python calculations | Multiprocessing |
| Image processing | Multiprocessing |
| Synchronous database driver | Multithreading |
| Async database driver | Asyncio |
| WebSocket server | Asyncio |
| Legacy blocking application | Multithreading |

---

## 7. Combining All Three

Consider an e-commerce application.

**Order processing involves:**
* Fetch customer information.
* Fetch inventory.
* Calculate discounts.
* Generate invoice.
* Send notifications.

**A possible architecture:**
* **Asyncio:** External API and asynchronous database calls.
* **ThreadPoolExecutor:** Blocking legacy SDK calls.
* **ProcessPoolExecutor:** CPU-intensive calculations.

### Example

```python
import asyncio
from concurrent.futures import ProcessPoolExecutor

def calculate_discount(amount):
    return amount * 0.10

async def fetch_customer():
    await asyncio.sleep(1)
    return {"id": 101}

async def fetch_inventory():
    await asyncio.sleep(1)
    return {"available": True}

async def main():

    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor() as pool:

        customer, inventory = await asyncio.gather(
            fetch_customer(),
            fetch_inventory()
        )

        discount = await loop.run_in_executor(
            pool,
            calculate_discount,
            1000
        )

        print(customer)
        print(inventory)
        print(discount)

if __name__ == "__main__":
    asyncio.run(main())
```

In production, manage executors at application scope and shut them down gracefully.

---

## 8. Advanced Concepts for Senior Developers

### Race condition
Concurrent operations access shared state and produce unpredictable results.

**Solution:**
* Locks
* Atomic operations
* Transactions
* Avoid shared mutable state

### Deadlock
Two or more threads wait indefinitely for resources held by one another.

**Prevention:**
* Consistent lock ordering
* Avoid nested locks
* Keep critical sections small
* Use timeouts

### Starvation
A task does not receive sufficient access to required resources.

### Thread pool exhaustion
All workers are blocked, preventing new tasks from starting.

**Solutions:**
* Appropriate pool sizing
* Timeouts
* Concurrency limits
* Async I/O where suitable

### Backpressure
Prevents producers from overwhelming consumers.

**Solutions:**
* Bounded queues
* Rate limiting
* Semaphores
* Load shedding

### Cancellation
Async tasks can be cancelled using:

```python
task.cancel()
```

Handle cancellation using `asyncio.CancelledError` and clean up resources.

### Context switching
Switching execution between threads or processes involves scheduler overhead and state management.

### Fork vs Spawn
* **Fork:** Child process starts from a copy of parent process state.
* **Spawn:** Starts a fresh Python interpreter.

> Python 3.14 changed the POSIX multiprocessing default to `forkserver`. Do not assume `fork` is always the default.

---

## 9. Thirty Senior-Level Interview Questions

### Core concepts
1. What is the difference between concurrency and parallelism?
2. What is GIL and why was it introduced?
3. If Python has GIL, why do we need multithreading?
4. Can multiple threads execute simultaneously in Python?
5. What is the difference between process and thread?
6. What is a race condition?
7. Difference between Lock and RLock?
8. What is deadlock?
9. What is ThreadPoolExecutor?
10. What is ProcessPoolExecutor?

### Asyncio
11. What is an event loop?
12. Difference between `async` and `await`?
13. Difference between coroutine and Task?
14. Difference between `gather()` and `create_task()`?
15. What happens if `time.sleep()` is used inside async code?
16. Can asyncio execute CPU-intensive operations?
17. What is `asyncio.Semaphore`?
18. Difference between `asyncio.Lock` and `threading.Lock`?
19. How does `asyncio.gather()` handle exceptions?
20. What is `TaskGroup`?

### Advanced questions
21. You have 10,000 API requests. Would you use threads or asyncio?
22. Your application is CPU-intensive. How would you improve performance?
23. Can asyncio and multiprocessing work together?
24. What happens if a worker thread raises an exception?
25. Difference between `fork` and `spawn`?
26. Difference between multiprocessing `Queue` and `Pipe`?
27. How would you prevent memory growth in asyncio?
28. How would you handle a downstream API taking 30 seconds?
29. How would you debug poor concurrency performance?
30. Explain a production architecture combining all three models.

### Important interview answer: 10,000 API calls
I would generally choose **asyncio** if the HTTP client supports asynchronous I/O.

**I would introduce:**
* Semaphore for concurrency limits.
* Connection pooling.
* Request timeouts.
* Retry with exponential backoff.
* Circuit breaker where appropriate.
* Monitoring of downstream latency.

### Important interview answer: CPU-intensive application
**I would:**
* Profile the application.
* Identify bottlenecks.
* Optimize algorithms.
* Consider native/vectorized libraries.
* Use multiprocessing where appropriate.
* Benchmark the results.

---

## 10. Coding Interview Problems

**Practice implementing these:**
1. Run 10 functions concurrently using threads.
2. Calculate squares using multiprocessing.
3. Fetch 100 URLs using asyncio.
4. Limit API calls to 10 concurrent requests.
5. Implement a thread-safe counter.
6. Implement producer-consumer architecture.
7. Implement asynchronous timeout.
8. Cancel an asynchronous task.
9. Implement retry with exponential backoff.
10. Implement bounded queue processing.
11. Implement `ProcessPoolExecutor`.
12. Combine asyncio and `ProcessPoolExecutor`.

### Five practical coding exercises

#### Exercise 1: API aggregator
Call five external services concurrently.

**Requirements:**
* Different timeouts.
* Partial failure handling.
* Retry policy.
* Maximum concurrency.
* Response aggregation.

#### Exercise 2: Producer-consumer

**Requirements:**
* One producer.
* Three consumers.
* Thread-safe queue.
* Graceful shutdown.
* Exception handling.

#### Exercise 3: CPU calculation
Calculate the sum of squares for one million numbers using:
* Sequential execution.
* Multithreading.
* Multiprocessing.

Compare performance.

#### Exercise 4: Async cancellation
Create five workers.

**Requirements:**
* Cancel one worker.
* Allow others to complete.
* Handle `CancelledError`.
* Release resources.

#### Exercise 5: Production debugging
An API has poor throughput.

**Investigate:**
* CPU utilization.
* Memory consumption.
* Thread count.
* Event loop blocking.
* Database connection pool.
* External API latency.
* Lock contention.
* Queue backlogs.

---

## 11. Quick Revision Cheat Sheet

* **Multithreading:** Multiple threads. Shared memory. Best for blocking I/O. GIL limits Python bytecode parallelism in traditional CPython. APIs: `Thread`, `Lock`, `RLock`, `Queue`, `ThreadPoolExecutor`.
* **Multiprocessing:** Multiple processes. Separate memory. CPU parallelism. Best for CPU-intensive workloads. APIs: `Process`, `Pool`, `Queue`, `Pipe`, `ProcessPoolExecutor`.
* **Asyncio:** Coroutine-based concurrency. Event-loop-driven. Cooperative scheduling. Best for concurrent asynchronous I/O. APIs: `async`, `await`, `gather`, `create_task`, `TaskGroup`, `Semaphore`.
* **Synchronization:** `Lock` (mutual exclusion), `RLock` (reentrant lock), `Semaphore` (concurrency limit), `Event` (signaling), `Condition` (conditional synchronization), `Queue` (producer-consumer communication).
* **Performance:** CPU-bound -> Multiprocessing. Blocking I/O -> Multithreading. Asynchronous I/O -> Asyncio. Native code releasing GIL -> Potentially multithreading. Always profile and benchmark.

---

## 12. Seven-Day Study Plan

| Day | Topics |
| :--- | :--- |
| **Day 1** | Concurrency, parallelism, GIL |
| **Day 2** | Multithreading, locks, deadlocks |
| **Day 3** | Multiprocessing, IPC, pickling |
| **Day 4** | Asyncio, event loop, coroutines |
| **Day 5** | `TaskGroup`, cancellation, semaphore |
| **Day 6** | Practical coding challenges |
| **Day 7** | Mock interview and system design |

---

## 13. Official Python Resources

* Python concurrent execution: https://docs.python.org/3/library/concurrency.html
* Threading: https://docs.python.org/3/library/threading.html
* Multiprocessing: https://docs.python.org/3/library/multiprocessing.html
* Asyncio: https://docs.python.org/3/library/asyncio.html
* Free-threaded Python: https://docs.python.org/3/howto/free-threading-python.html

---

## Final Interview Advice

For a 10-year experienced Python developer, don't just memorize definitions.

**Be prepared to explain:**
* How Python schedules tasks internally.
* How the GIL affects performance.
* How to select the right concurrency model.
* How to handle failures and cancellation.
* How to prevent race conditions and deadlocks.
* How to implement backpressure.
* How to debug production performance.
* How to design scalable concurrent applications.

The most important senior-level skill is explaining why you selected a particular concurrency model, what trade-offs it introduces, and how you would measure its effectiveness in production.