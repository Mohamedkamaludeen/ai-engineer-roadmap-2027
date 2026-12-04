# Interview answers — Module 01: Python Programming for AI Engineering

## 1. Explain Python's variable model. Is Python pass-by-value or pass-by-reference?

**Short answer (what must be in the first 30 seconds):** Names are bound to objects. Arguments are passed by object reference: the callee gets a new name for the same object.

**Detailed answer:** Assignment never copies an object; it binds a name. When you call a function, each parameter becomes a local name for the object the caller passed. Mutating that object is visible to the caller, while rebinding the parameter is not. This is often called "call by sharing", and it behaves like passing object references in Java.

**Be ready for:** What changes for immutable arguments? How do you protect a caller's list from modification? What does `x += 1` do to the caller's variable?

## 2. When would you choose a tuple over a list, and a set over a list?

**Short answer (what must be in the first 30 seconds):** Tuple for fixed-shape records and hashable keys. Set for uniqueness and fast membership tests.

**Detailed answer:** A tuple communicates "this structure does not change" and can be a dictionary key when its elements are hashable. A set gives average O(1) membership against O(n) for a list, and expresses union, intersection and difference directly. The costs are no ordering and the need for hashable elements.

**Be ready for:** How is average O(1) membership achieved? What happens if an element's hash changes after insertion? What would you use if you need uniqueness and order?

## 3. What is a closure, and where do AI codebases use them?

**Short answer (what must be in the first 30 seconds):** A function that keeps access to variables from the scope where it was defined.

**Detailed answer:** The inner function holds references to the enclosing variables, not copies of their values. Closures implement decorators, configured callbacks, learning-rate schedules and tool functions bound to a user's context. Late binding in loops is the classic trap: closures created in a loop all see the final value unless it is bound as a default argument or through functools.partial.

**Be ready for:** How does `nonlocal` change the behaviour? When would you use a class instead? How does functools.partial compare?

## 4. Walk me through writing a decorator that measures latency and supports both sync and async functions.

**Short answer (what must be in the first 30 seconds):** Return a wrapper chosen by checking whether the target is a coroutine function, use functools.wraps, and record time in a finally block.

**Detailed answer:** A decorator receives a function and returns a replacement. For async targets the wrapper itself must be `async def` and must await the call; otherwise you measure only the creation of the coroutine, which takes microseconds. Recording in `finally` captures failed calls as well. Use `time.perf_counter()` because it is monotonic and high resolution.

**Be ready for:** How would you add a parameter such as the metric name? Why is `time.time()` a poor choice? What breaks if you leave out functools.wraps in FastAPI?

## 5. Explain generators and when you would not use one.

**Short answer (what must be in the first 30 seconds):** Functions that yield values lazily and suspend their state. Avoid them when you need random access, length or several passes.

**Detailed answer:** A generator produces items on demand, so memory stays constant whatever the dataset size, and stages compose into a pipeline. Avoid one when the data is small and reused, when you need to shuffle or index, or when deferred errors would be confusing: a bug inside a generator surfaces where it is consumed, not where it was created.

**Be ready for:** How does `yield from` help? How would you batch a generator? How do you shuffle data that does not fit in memory?

## 6. Explain the GIL and its practical effect on AI workloads.

**Short answer (what must be in the first 30 seconds):** In standard CPython one thread executes bytecode at a time, so threads do not speed up pure-Python CPU work.

**Detailed answer:** Threads still help with I/O because the lock is released while waiting, and native libraries such as NumPy and PyTorch release it during heavy kernels. CPU-bound Python, such as custom tokenisation or parsing, needs processes or vectorised code. That is why data loaders use worker processes. Free-threaded builds remove the lock, with some single-thread cost and dependence on extension support, so check the libraries you need before relying on them.

**Be ready for:** Why do data loader workers use processes? What is the cost of moving data between processes? How would you prove that the GIL is your bottleneck?

## 7. How does asyncio concurrency differ from a thread pool in a Java service?

**Short answer (what must be in the first 30 seconds):** One thread runs many coroutines that switch only at await points, so it is cooperative rather than pre-emptive.

**Detailed answer:** Because switching happens only at `await`, shared state is easier to reason about and thousands of idle connections are cheap. The cost is that any blocking call freezes everything. Java's platform threads are pre-emptive, so one blocked thread does not stop the others. Java virtual threads resemble coroutines in cost while keeping blocking-style code.

**Be ready for:** How do you limit concurrency? What happens to other tasks when one fails inside gather, compared with TaskGroup? How do you cancel a call when the client disconnects?

## 8. How do you test code that calls an external model API?

**Short answer (what must be in the first 30 seconds):** Separate pure logic from I/O, inject the client, use a fake in unit tests and keep a small set of live contract tests.

**Detailed answer:** Most behaviour, such as prompt building, parsing, retries and fallback, can be tested deterministically with a fake client returning scripted responses, including malformed output, timeouts and rate limits. A few live tests, run on a schedule, detect provider changes. Quality of the generated text is a separate concern handled with evaluation datasets, not unit assertions.

**Be ready for:** Where would you patch if the client is imported by name? What would you record from live calls? How do you test streaming?

## 9. Compare dataclasses, Pydantic models, TypedDict and plain dictionaries for passing structured data.

**Short answer (what must be in the first 30 seconds):** Dataclass for trusted internal data, Pydantic at trust boundaries, TypedDict for typing existing dicts, plain dict for short-lived dynamic data.

**Detailed answer:** Dataclasses are standard library, light, and do not validate. Pydantic validates and coerces, serialises and produces JSON Schema, which makes it natural for API bodies and structured LLM output, at some runtime cost. TypedDict only informs the type checker. Validating once at the edge and passing typed objects inward keeps the core simple and fast.

**Be ready for:** When is Pydantic's coercion dangerous? How do frozen dataclasses help caching? How would you version these schemas?

## 10. A Python service's memory grows until it is killed. How do you investigate?

**Short answer (what must be in the first 30 seconds):** Confirm the growth pattern, compare tracemalloc snapshots, look for unbounded caches, globals and references held by closures or tasks.

**Detailed answer:** First separate a leak from fragmentation or a legitimately large cache by plotting resident memory against traffic. Then compare tracemalloc snapshots by allocation site. Typical causes are module-level dictionaries used as caches, lru_cache on methods (which keeps instances alive), background tasks that are never finished, logging handlers holding records, and native memory such as tensors still referenced. Reference cycles are collected eventually, so they rarely explain steady growth on their own.

**Be ready for:** Why can memory stay high after objects are freed? How does lru_cache on an instance method leak? What if tracemalloc shows nothing?

## 11. Design the Python project structure for a small AI service you expect to maintain for years.

**Short answer (what must be in the first 30 seconds):** A src-layout package with domain logic separate from adapters, typed settings, tests by layer, locked dependencies and automated checks.

**Detailed answer:** Keep pure functions (prompt assembly, chunking, scoring) free of framework imports. Put providers, storage and HTTP in adapters behind small protocols, so a model or database can be swapped and faked. Load configuration once into a typed settings object. Use pyproject.toml with a lock file, a formatter, a linter, a type checker and pytest in CI. Version prompts and evaluation datasets beside the code because they change behaviour as much as code does.

**Be ready for:** Where would notebooks live? How do you stop circular imports? What would you deliberately not abstract yet?
