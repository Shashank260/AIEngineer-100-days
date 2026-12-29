# S05 (M0.1) — Async Python & Concurrency in Practice (Comprehensive Reference)

**Track / Module:** SWE · Engineering Practices (L0: Software Engineering Fundamentals)  
**Purpose:** Complete, deep-dive reference covering everything from core mental models to production patterns and common traps in Python `asyncio`.

---

## Table of Contents

1. [Core Mental Model: Coroutines, `async/await` & Function Coloring](#1-core-mental-model-coroutines-asyncawait--function-coloring)
2. [How the Event Loop Actually Works](#2-how-the-event-loop-actually-works)
3. [Entry Points & Lifecycles (`.py` vs. Jupyter vs. FastAPI / Uvicorn)](#3-entry-points--lifecycles-py-vs-jupyter-vs-fastapi--uvicorn)
4. [Tasks vs. Coroutines & Execution Ordering](#4-tasks-vs-coroutines--execution-ordering)
5. [Orchestrating Multiple Tasks (`gather` vs. `TaskGroup`)](#5-orchestrating-multiple-tasks-gather-vs-taskgroup)
6. [Non-Blocking I/O & FastAPI Request Concurrency](#6-non-blocking-io--fastapi-request-concurrency)
7. [Avoiding Blocking Calls (`to_thread` vs. `ProcessPoolExecutor` & the GIL)](#7-avoiding-blocking-calls-to_thread-vs-processpoolexecutor--the-gil)
8. [Bounded Concurrency (`asyncio.Semaphore` vs. `threading.Semaphore`)](#8-bounded-concurrency-asynciosemaphore-vs-threadingsemaphore)
9. [Timeouts, Exponential Backoff & Jitter](#9-timeouts-exponential-backoff--jitter)
10. [End-to-End Production Example (RAG Ingestion Pipeline)](#10-end-to-end-production-example-rag-ingestion-pipeline)
11. [Quick Troubleshooting & Common Traps](#11-quick-troubleshooting--common-traps)

---

## 1. Core Mental Model: Coroutines, `async/await` & Function Coloring

* **Coroutine Object (`async def`):**
  * Defining a function with `async def` and calling it (`c = my_func()`) does **not** run its body immediately.
  * It returns a **coroutine object** — a pausable, awaitable object sitting in memory.
  * Leaving a coroutine unawaited triggers a `RuntimeWarning: coroutine '...' was never awaited`.

* **What `await` Actually Means:**
  > *"Pause this coroutine chain at this line until the awaited operation finishes—and **if** it is waiting on I/O, yield control back to the **single event loop** so other already-scheduled tasks can run."*

* **No Paradox (Where the Event Loop Lives):**
  * Your `async def` functions are **not** event loops.
  * There is only **one** event loop sitting *above* all your functions (like a single conductor).
  * When a deeply nested coroutine hits `await some_io()`, Python pauses that entire coroutine chain and hands control **all the way back up** to that single event loop:
    ```text
    Event Loop (single scheduler — lives outside your functions)
       │
       ├── drives Task A: main() ──await──▶ helper() ──await──▶ httpx.get(...)
       │                                                          │
       │ ◀──────────── pauses Task A & yields back up ────────────┘
       │
       └── now drives Task B: other_request() ──await──▶ asyncio.sleep(1)
    ```

* **Function Coloring:**
  * Any function that contains `await` must itself be `async def` (otherwise `SyntaxError`).
  * `async/await` acts like a separate "universe" because every caller between the I/O wait and the event loop must be `async def` to let the pause propagate upward.
  * **When `async` helps vs. doesn't help:**
    * Awaiting your own pure-Python coroutine (`x = await add_async(2, 3)`) is functionally **sequential**—no concurrency gain.
    * Concurrency savings only appear when **multiple Tasks** are overlapping their **I/O wait times** (network, DB, LLM APIs, disk). In a web server like FastAPI, *other users' incoming requests* are the overlapping tasks.

---

## 2. How the Event Loop Actually Works

* **Single Process, Single Thread, Cooperative Multitasking:**
  * The event loop is **Python code** (a `while` loop managing a ready queue, timers, and waiting I/O) running on **one OS thread** inside your Python process.
  * It is **cooperative**, not preemptive: a task runs until it finishes or voluntarily hits an `await` checkpoint. A tight loop without `await` prevents every other task on that loop from running.

* **Event Loop vs. OS Thread Context Switch:**
  * **OS Thread/Process Switch (Preemptive):** OS kernel timer interrupts a thread at any instruction, saves CPU registers/stack state (heavy, MBs of stack memory).
  * **Asyncio Switch (Cooperative, User-Space):** Python's event loop suspends a lightweight coroutine frame (typically KBs) and resumes another ready task inside the same thread.

* **The OS Kernel's Role (I/O Multiplexing):**
  * When no tasks are ready to run, the event loop asks the OS kernel (**`epoll`** on Linux, **`kqueue`** on macOS, **`IOCP`** on Windows) to watch registered network sockets/timers and wake the process up when data arrives—using zero CPU while idle.

```text
┌────────────────────────────────────────────────┐
│  Your Python Process (Single Thread)           │
│  ┌──────────────────────────────────────────┐  │
│  │  Event Loop (Python while loop)          │  │
│  │  Ready Queue: [t1, t2]   Timers / Wait   │  │
│  └──────────────────┬───────────────────────┘  │
└─────────────────────┼──────────────────────────┘
                      │ (wait / wake-up signal)
                      ▼
┌────────────────────────────────────────────────┐
│  OS Kernel (epoll / kqueue / IOCP)             │
│  Watches network sockets & timers              │
└────────────────────────────────────────────────┘
```

---

## 3. Entry Points & Lifecycles (`.py` vs. Jupyter vs. FastAPI / Uvicorn)

### What `asyncio.run(main())` Does
Used to enter the async world from ordinary synchronous Python (when no loop is running yet):
1. Creates a **new** event loop.
2. Runs `main()` until it returns or raises an exception.
3. **Cancels** any remaining pending tasks, cleans up async generators, and shuts down the default thread pool.
4. **Closes** the event loop and returns the result of `main()`.

### Why `if __name__ == "__main__": asyncio.run(main())` Is Mandatory
* Python sets `__name__ = "__main__"` only when a file is executed **directly from the CLI** (`python app.py`). When imported (`from app import helper`), `__name__` is `"app"`.
* Without this guard:
  1. Importing the file in another script or `pytest` **unintentionally runs `main()`**.
  2. Importing it inside an already-running loop (Jupyter, FastAPI, `pytest-asyncio`) raises `RuntimeError: asyncio.run() cannot be called from a running event loop`.
  3. On **Windows**, spawning processes with `ProcessPoolExecutor` re-imports the script, causing **infinite process spawning / crashes**.

### Environment Comparison

| Environment | Who owns the Event Loop? | How async code is run | Fate of unawaited tasks when `main()` ends |
| :--- | :--- | :--- | :--- |
| **`.py` script** | `asyncio.run(main())` creates and closes it | `if __name__ == "__main__": asyncio.run(main())` | **Cancelled** immediately when `main()` returns and loop closes |
| **Jupyter Notebook** | `ipykernel` keeps a loop running continuously | Top-level `await main()` (`asyncio.run()` raises `RuntimeError`) | Usually finish because the loop stays alive (though GC can still drop unreferenced tasks) |
| **FastAPI (`uvicorn`)** | Uvicorn (ASGI server) runs a loop continuously | `async def` endpoints scheduled as coroutines; `def` endpoints run in a worker thread pool | Usually finish unless the server restarts or GC collects dangling tasks |

---

## 4. Tasks vs. Coroutines & Execution Ordering

* **Coroutine (`c = task_1()`):** Pausable object in memory; **not** scheduled on the event loop.
* **Task (`t = asyncio.create_task(task_1())`):** A wrapper around a coroutine that registers it on the event loop's **ready queue** (FIFO).

* **`await coro()` vs. `await task`:**
  * **`await task_1()`** does **not** create a new Task. It runs `task_1()` directly inside the *current* Task as a chained coroutine (e.g., `task_1 -> await task_2 -> await task_3 -> await task_4` are all inside a single Task).
  * **`await t`** waits for an *already-scheduled* Task `t` to finish.

* **When Does a Scheduled Task Start?**
  * `t = asyncio.create_task(worker())` queues `worker()` into the ready queue; it does **not** execute on that exact line.
  * It starts running as soon as the parent coroutine hits **any** `await` (`await t2`, `await asyncio.sleep(0)`, `await asyncio.sleep(2)`, or an API call).
  * Always keep a **strong reference** to created tasks and `await` them (1) to ensure completion, (2) to get return values, and (3) to surface exceptions. Without a strong reference, Python's garbage collector may destroy the task mid-run.

* **Execution Ordering Trace (`t1` scheduled before `t2`, only `t2` awaited):**
  ```python
  import asyncio

  async def task_1():
      print("T1 start")
      await asyncio.sleep(3)
      print("T1 end")

  async def task_2():
      print("T2 start")
      await asyncio.sleep(1)
      print("T2 end")

  async def main():
      t1 = asyncio.create_task(task_1())  # Ready Queue: [t1]
      t2 = asyncio.create_task(task_2())  # Ready Queue: [t1, t2]
      await t2  # main() pauses & yields to event loop; ready tasks run
      print("main end")

  if __name__ == "__main__":
      asyncio.run(main())
  ```
  * `t1` starts **first** (FIFO ready queue order), prints `"T1 start"`, and pauses at `sleep(3)`. It does **not** need to finish before `t2` starts.
  * `t2` starts, prints `"T2 start"`, pauses at `sleep(1)`.
  * At $t = 1\text{s}$, `t2` prints `"T2 end"`, and `main()` resumes to print `"main end"`.
  * **Output in `.py` script:** `T1 start`, `T2 start`, `T2 end`, `main end` (`t1` is cancelled!).
  * **Output in Jupyter:** `T1 start`, `T2 start`, `T2 end`, `main end`, and ~2s later `T1 end`.

---

## 5. Orchestrating Multiple Tasks (`gather` vs. `TaskGroup`)

* **`asyncio.gather(a(), b(), c())`** wraps coroutines into Tasks/Futures and runs them **concurrently** (interleaved wait times on one thread, **not** serial end-to-end):
  * Serial (`await a(); await b(); await c()` with 2s, 1s, 3s): **~6s**.
  * Concurrent (`gather`): **~3s**, returning results in **input order** (`[res_a, res_b, res_c]`), not completion order.

| Construct | Behavior when one task fails | Result / Error handling | When to use |
| :--- | :--- | :--- | :--- |
| **`asyncio.TaskGroup`** *(Python 3.11+)* | **Auto-cancels** all sibling tasks; waits for all tasks to finish before exiting (no dangling tasks) | `t.result()` after the `async with` block; raises `ExceptionGroup` | All-or-nothing workflows (fail fast, save API time/cost) |
| **`asyncio.gather()`** *(default)* | Does **not** cancel sibling tasks (orphans may keep running in Jupyter/FastAPI) | Returns a `list` in input order; raises first exception | Legacy code (`TaskGroup` is safer for fail-fast) |
| **`asyncio.gather(..., return_exceptions=True)`** | Does **not** cancel siblings; lets all tasks complete | Returns a `list` mixing normal values and `Exception` objects | Partial-success workflows (e.g., keep 198 embeddings even if 2 fail) |

---

## 6. Non-Blocking I/O & FastAPI Request Concurrency

* **The Trap:** Writing `async def` alone does **not** make a function non-blocking. Inside libraries must also support `await`. Calling a sync blocking client (like `requests.get()`) inside `async def` freezes the entire event loop thread.
* **Use Async-Capable Clients:**
  * HTTP: `requests` $\rightarrow$ **`httpx.AsyncClient`** or **`aiohttp`**
  * Postgres: `psycopg2` $\rightarrow$ **`asyncpg`**
  * LLM SDKs: sync client $\rightarrow$ **`AsyncOpenAI`** / async SDK client
  * Reuse a single `httpx.AsyncClient` via `async with` for connection pooling.

* **How FastAPI + Uvicorn Handle Requests:**

| Deployment / Endpoint Style | What runs? | How requests execute |
| :--- | :--- | :--- |
| **Single worker (`uvicorn main:app`) + `async def` with non-blocking I/O** | 1 process, 1 thread, 1 event loop | **Concurrent** — requests overlap while waiting at `await` (DB, HTTP, LLM APIs) |
| **Single worker + regular `def` endpoint** | Main loop + worker thread pool | **Concurrent** across worker threads (up to thread pool limit) |
| **Single worker + `async def` with blocking call / heavy CPU** | 1 event loop gets frozen | **Degrades to sequential** — blocks all other requests on that worker (even `/health`) |
| **Multiple workers (`uvicorn main:app --workers 4`)** | 4 OS processes, **4 independent event loops** | **Concurrent + parallel across CPU cores** |

---

## 7. Avoiding Blocking Calls (`to_thread` vs. `ProcessPoolExecutor` & the GIL)

### What `time.sleep()` Actually Blocks
* `time.sleep()` pauses only the **calling thread** (not the whole OS process), and CPython releases the GIL while sleeping.
* Calling `time.sleep()` directly inside `async def` freezes the **event loop thread**, blocking all async tasks.
* Calling `await asyncio.to_thread(time.sleep, 5)` pauses only **one worker thread** while the event loop stays free.
* Calling `await asyncio.sleep(5)` pauses **no thread at all**—only that coroutine/task yields.

### The GIL & Multi-Threading Truth
* In CPython (e.g., 3.11), the **GIL (Global Interpreter Lock)** allows only one thread to execute Python bytecode at a time.
* **CPU-bound work** (huge Python loops): GIL prevents parallel speedup with threads.
* **I/O-bound work** (network, DB, `boto3`, `time.sleep`): CPython generally **releases the GIL while waiting**, so worker threads work well.

### Choosing the Right Offloading Strategy

| Work Type | Examples | Solution | Key Notes & Trade-offs |
| :--- | :--- | :--- | :--- |
| **Native Async I/O** | `httpx`, `AsyncOpenAI`, `asyncpg` | Direct `await` | Lightest and most scalable |
| **Blocking Sync I/O** | `requests.get()`, `boto3`, `psycopg2`, sync file I/O | **`await asyncio.to_thread(fn, ...)`** | Reuses worker threads in the **same main process**. Event loop stays free; GIL released during I/O wait |
| **Heavy Pure-Python CPU** | Large PDF/HTML parsing, heavy regex, big Python loops | **`await loop.run_in_executor(pool, fn, ...)`** with **`ProcessPoolExecutor`** | Separate OS processes (separate memory & GIL) for true CPU parallelism. Workers run **synchronous functions** (they do **not** run their own event loops) |
| **C/CUDA-backed Compute** | NumPy, PyTorch GPU inference | Direct or dedicated model worker | Often releases GIL in C/CUDA; multiple processes can waste VRAM |

* **`ProcessPoolExecutor` Rules:**
  1. Always guard entry points with `if __name__ == "__main__":` (mandatory on Windows).
  2. Worker functions must be **top-level** (not nested/`lambda`), and inputs/outputs must be **picklable** (no open sockets/DB connections).
  3. **Reuse the pool** (e.g., create once in FastAPI `lifespan` on startup, close on shutdown) rather than spawning processes per request.

---

## 8. Bounded Concurrency (`asyncio.Semaphore` vs. `threading.Semaphore`)

* **Why Bound Concurrency?**
  * Sending hundreds/thousands of async API calls at once (**unbounded concurrency**) triggers **`429 Too Many Requests`** rate limits and can exhaust sockets, DB pools, or RAM.
* **Sliding-Window Mental Model:**
  * `asyncio.Semaphore(3)` acts as a **counter** with 3 permits. When a task enters `async with sem:`, the counter decrements; when it exits, it increments and immediately admits the next waiting task.

* **Why `threading.Semaphore` Causes a Deadlock in `asyncio`:**
  * In normal multi-threading, blocking Thread 2 lets Thread 1 keep running and eventually release the permit.
  * In `asyncio`, `task_1` and `task_2` run on the **same OS thread (the Event Loop thread)**:
    ```text
    1. task_1 acquires threading.Semaphore(1)  (counter: 1 -> 0)
    2. task_1 hits `await asyncio.sleep(2)` and pauses (still holding the semaphore!)
    3. Event loop switches to task_2
    4. task_2 tries to acquire threading.Semaphore(1) -> sees 0
    5. threading.Semaphore BLOCKS/FREEZES the entire Event Loop thread!
    6. DEADLOCK:
       - task_1 must run on the Event Loop thread to release the semaphore.
       - task_2 is freezing the Event Loop thread waiting for task_1 to release it.
    ```
  * **`asyncio.Semaphore` prevents this** because `async with sem:` uses `await` to pause **only the waiting coroutine**, keeping the event loop free to resume `task_1`.

* **Key Rules:**
  1. **Share ONE instance:** Create `asyncio.Semaphore(n)` once in the parent (`main()` or FastAPI `lifespan`/`app.state`) and pass it to every task. Creating it *inside* each child task defeats the limit completely.
  2. **Concurrency limit $\neq$ Rate limit (RPM/TPM):** `Semaphore(5)` only caps *simultaneous in-flight* calls. If calls finish in 0.1s, it can still send ~50 req/sec (~3,000 RPM) and trigger `429`. Pair with token-bucket rate limiters and backoff in production.

---

## 9. Timeouts, Exponential Backoff & Jitter

* **Timeout (`asyncio.timeout`, Python 3.11+):**
  * Prevents a hung API call from waiting forever and **holding a `Semaphore` slot indefinitely**.
  * Automatically cancels the inner operation after the deadline and raises `TimeoutError`.

* **Exponential Backoff + Jitter:**
  * On transient errors (`429 Too Many Requests`, `503 Server Busy`), do not retry immediately.
  * Double the wait time after each failure: $1\text{s} \rightarrow 2\text{s} \rightarrow 4\text{s}$ ($2^{\text{attempt}}$).
  * Add a small random **jitter** (e.g., `+ random.uniform(0, 0.5)`) so 20 failed tasks don't wake up and hit the API at the exact same millisecond.
  * **Crucial Trick:** Sleep **outside** `async with sem:` so a task waiting to retry releases its slot for other ready tasks.

```python
import asyncio
import random

async def call_with_retry(prompt: str, sem: asyncio.Semaphore, max_retries: int = 3) -> str:
    for attempt in range(max_retries):
        try:
            async with sem:
                async with asyncio.timeout(5.0):
                    await asyncio.sleep(0.5)  # Replace with real async API call
                    return f"ok: {prompt}"
        except (TimeoutError, RuntimeError):
            if attempt == max_retries - 1:
                raise
            delay = (2 ** attempt) + random.uniform(0, 0.5)
            await asyncio.sleep(delay)  # Sleep outside `sem` to free the slot
```

---

## 10. End-to-End Production Example (RAG Ingestion Pipeline)

Combines **all S05 patterns**: `asyncio.to_thread()` (sync I/O), `ProcessPoolExecutor` (CPU-bound), native `await` (async I/O), `asyncio.Semaphore` (bounded concurrency), `asyncio.TaskGroup` (structured concurrency), and `if __name__ == "__main__":`.

```python
# rag_pipeline_demo.py
import asyncio
import time
from concurrent.futures import ProcessPoolExecutor

# Step 1: Sync SDK (e.g., boto3 S3 download) -> Blocking I/O
def sync_download(doc_id: str) -> str:
    time.sleep(1.0)
    return f"Raw text of {doc_id}. " * 100

# Step 2: Heavy pure-Python text cleaning / chunking -> CPU-bound (top-level for pickling)
def cpu_clean_and_chunk(raw_text: str) -> list[str]:
    cleaned = " ".join(raw_text.lower().split())
    return [cleaned[i : i + 200] for i in range(0, len(cleaned), 200)]

# Step 3: Modern Async API (e.g., httpx / AsyncOpenAI embeddings) -> Non-blocking I/O
async def async_embed(chunks: list[str]) -> int:
    await asyncio.sleep(0.5)
    return len(chunks)

async def ingest_doc(
    doc_id: str,
    pool: ProcessPoolExecutor,
    sem: asyncio.Semaphore,
) -> str:
    loop = asyncio.get_running_loop()
    async with sem:
        raw = await asyncio.to_thread(sync_download, doc_id)
        chunks = await loop.run_in_executor(pool, cpu_clean_and_chunk, raw)
        count = await async_embed(chunks)
        return f"{doc_id}: embedded {count} chunks"

async def main():
    docs = [f"doc-{i}" for i in range(1, 7)]
    sem = asyncio.Semaphore(3)  # Max 3 docs processed concurrently

    with ProcessPoolExecutor(max_workers=2) as pool:
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(ingest_doc(d, pool, sem)) for d in docs]

    for t in tasks:
        print(t.result())

if __name__ == "__main__":
    asyncio.run(main())
```

---

## 11. Quick Troubleshooting & Common Traps

| Symptom / Error | Likely Cause | Fix |
| :--- | :--- | :--- |
| `RuntimeWarning: coroutine '...' was never awaited` | Called `async def` without `await`, `create_task()`, or `asyncio.run()` | Add `await` or schedule properly |
| `RuntimeError: asyncio.run() cannot be called from a running event loop` | Called `asyncio.run()` inside Jupyter, FastAPI, or imported a script missing `__main__` guard | Use `await main()` in Jupyter; add `if __name__ == "__main__":` |
| `async def` endpoint freezes the whole FastAPI worker | Used `requests.get()`, `time.sleep()`, or heavy CPU loop directly inside `async def` | Switch to async client, `asyncio.to_thread()`, or `ProcessPoolExecutor` |
| Background task disappears / never finishes in `.py` | Created with `create_task()` without awaiting or keeping a strong reference | `await` it, or use `asyncio.TaskGroup` / `asyncio.gather()` |
| Program hangs forever with semaphore | Used `threading.Semaphore` inside `async def` | Switch to `asyncio.Semaphore` |
| `Semaphore(5)` doesn't limit concurrency at all | Created `Semaphore(5)` *inside* the worker coroutine instead of sharing one instance | Create once in parent/`lifespan` and pass it in |
| Still getting `429 Rate Limit` with `Semaphore(5)` | Fast API responses exceed per-minute quotas (RPM/TPM) | Add rate limiting + exponential backoff with jitter outside `async with sem:` |