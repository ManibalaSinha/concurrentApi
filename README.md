# High-Concurrency Task Counter API

## Project Overview

Design and optimize a Python backend API that supports concurrent task counter updates while maintaining data consistency, preventing duplicate updates, and measuring performance under concurrent workloads.

The project focuses on identifying race conditions, implementing synchronization strategies, benchmarking concurrent operations, and making evidence-based engineering decisions.

## Project Objectives

- Maintain accurate counter values under concurrent updates.
- Prevent lost updates and race conditions.
- Prevent duplicate increments using request idempotency.
- Compare synchronization strategies.
- Measure throughput, average latency, and p95 latency.
- Evaluate performance under increasing concurrency.
- Validate correctness through automated tests.

---

# Task 1: Establish a Baseline for Concurrent Counter Operations

### Description

Develop an in-memory task counter and expose increment, read, and reset operations through FastAPI.

Simulate concurrent counter updates using Python's `ThreadPoolExecutor` and establish a baseline for correctness and performance.

### Implementation

- Create a shared task counter.
- Implement increment, read, and reset operations.
- Expose counter operations through FastAPI endpoints.
- Simulate concurrent updates.
- Compare expected and actual counter values.
- Measure execution time and throughput.
- Identify potential lost updates.

### Expected Outcome

Establish a working API and baseline measurements for concurrent counter operations.

---

# Task 2: Implement and Compare Synchronization Strategies

### Description

Investigate race conditions and protect shared mutable state using synchronization mechanisms.

Implement and compare Lock, RLock, and Semaphore to understand their effects on data consistency and performance.

### Implementation

- Implement thread synchronization.
- Support multiple synchronization strategies.
- Allow runtime strategy selection.
- Validate synchronization configuration.
- Compare counter accuracy under concurrent workloads.
- Measure synchronization overhead and throughput.

### Expected Outcome

Identify how different synchronization mechanisms affect correctness, latency, and throughput.

---

# Task 3: Implement Request Idempotency and API Reliability

### Description

Implement request-level idempotency to prevent duplicate counter increments when clients retry requests.

Validate incoming API requests and ensure repeated request IDs do not produce additional updates.

### Implementation

- Define request and response schemas using Pydantic.
- Accept unique request IDs from clients.
- Implement duplicate request detection.
- Return the current counter value.
- Indicate whether a request produced a new update.
- Validate API request data.

### Expected Outcome

Ensure that repeated requests with the same request ID do not increment the counter more than once.

---

# Task 4: Develop a Concurrency Performance Benchmark

### Description

Build a repeatable benchmarking process to evaluate counter performance under concurrent workloads.

Use `ThreadPoolExecutor` to simulate multiple workers and measure execution time, average latency, p95 latency, throughput, and lost updates.

### Implementation

- Simulate 10,000 counter increment operations.
- Execute operations using 100 worker threads.
- Benchmark Lock, RLock, and Semaphore.
- Measure total execution time.
- Calculate average latency.
- Calculate p95 latency.
- Calculate throughput.
- Compare expected and actual counter values.
- Calculate lost updates.

### Expected Outcome

Produce comparable performance measurements for each synchronization strategy and identify potential performance bottlenecks.

---

# Task 5: Investigate Failure Scenarios and Performance Constraints

### Description

Investigate concurrency-related failures, synchronization overhead, duplicate requests, and performance degradation.

Evaluate whether the implementation maintains correctness and satisfies the operational performance requirements.

### Implementation

- Investigate lock contention.
- Examine duplicate client requests.
- Identify inconsistent counter updates.
- Evaluate behaviour under increasing concurrency.
- Measure p95 latency against the 100 ms target.
- Investigate database atomic operations and optimistic concurrency as alternative approaches.
- Evaluate transaction failures, bounded retries, and rollback requirements.

### Expected Outcome

Identify reliability and performance limitations and determine which areas require additional engineering improvements.

---

# Task 6: Validate, Optimize, and Select the Final Architecture

### Description

Validate the counter implementation through automated tests and benchmark analysis.

Evaluate correctness, idempotency, and performance. Document engineering trade-offs and select the most suitable synchronization approach based on measured evidence.

### Implementation

- Write automated concurrency tests.
- Verify counter accuracy.
- Test counter reset functionality.
- Validate duplicate request handling.
- Run repeated benchmark experiments.
- Compare synchronization strategies.
- Evaluate performance against operational constraints.
- Document optimization decisions.
- Establish a rollback approach for performance regressions.

### Expected Outcome

Demonstrate a reliable counter API with validated concurrency behaviour, documented performance measurements, and an evidence-based architecture decision.

---

## Technical Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **Request Validation:** Pydantic
- **Concurrency:** ThreadPoolExecutor, Lock, RLock, Semaphore
- **Benchmarking:** time.perf_counter()
- **Testing:** pytest
- **Data Storage:** In-memory counter

## API Endpoints

| Method | Endpoint | Description |
| GET | `/health` | Check application health |
| POST | `/counter/increment` | Increment counter with request ID |
| GET | `/counter` | Retrieve current counter |
| POST | `/counter/reset` | Reset counter |
| POST | `/counter/strategy` | Change synchronization strategy |

## Running the Project

Install dependencies:

```bash
pip install fastapi uvicorn pytest
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open API documentation:

```text
http://127.0.0.1:8000/docs
```

Run automated tests:

```bash
pytest -q
```

Run the concurrency benchmark:

```bash
python benchmark.py
```

## Performance Requirements

| Requirement | Target |
| Simulated concurrency | Up to 500 users |
| Counter accuracy | No lost updates |
| p95 API latency | Below 100 ms |
| Duplicate requests | No duplicate increments |
| Retry behaviour | Bounded retries |
| Failure handling | Safe recovery and rollback |

*Note: These are project targets. They should only be reported as achieved after the corresponding implementations and tests have been completed.*

## Engineering Decision-Making

The project emphasizes practical engineering judgment:

1. Identify whether lost updates originate from shared application state or database operations.
2. Evaluate whether synchronization overhead creates a performance bottleneck.
3. Compare alternative concurrency-control mechanisms.
4. Prioritize data consistency over raw throughput.
5. Prevent duplicate updates during client retries.
6. Reject or roll back optimizations that violate correctness or performance requirements.

## Final Goal

Demonstrate practical Python backend engineering by designing, implementing, testing, benchmarking, and optimizing a concurrent API while balancing data consistency, reliability, latency, and throughput.
