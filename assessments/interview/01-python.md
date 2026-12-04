# Interview questions — Module 01: Python Programming for AI Engineering

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/01-python.md`

## 1. Explain Python's variable model. Is Python pass-by-value or pass-by-reference?

*Beginner · Variables and data types*

**Follow-up questions**

- What changes for immutable arguments?
- How do you protect a caller's list from modification?
- What does `x += 1` do to the caller's variable?

**Scenario:** A preprocessing function appends a padding token to a token list, and the training set is found to grow on every epoch. Explain the bug and two ways to fix it.

## 2. When would you choose a tuple over a list, and a set over a list?

*Beginner · Collections*

**Follow-up questions**

- How is average O(1) membership achieved?
- What happens if an element's hash changes after insertion?
- What would you use if you need uniqueness and order?

**Scenario:** A script filters 5 million rows with `if row_id in blocked_ids`, where blocked_ids is a list of 200,000 values. It has been running for hours. What do you change?

## 3. What is a closure, and where do AI codebases use them?

*Intermediate · Functions*

**Follow-up questions**

- How does `nonlocal` change the behaviour?
- When would you use a class instead?
- How does functools.partial compare?

**Scenario:** You register five tools in a loop and every tool calls the last API endpoint. Diagnose the problem.

## 4. Walk me through writing a decorator that measures latency and supports both sync and async functions.

*Intermediate · Functions*

**Follow-up questions**

- How would you add a parameter such as the metric name?
- Why is `time.time()` a poor choice?
- What breaks if you leave out functools.wraps in FastAPI?

**Scenario:** A dashboard shows model calls completing in 0.02 ms while users wait 4 seconds. What is wrong with the timing decorator?

## 5. Explain generators and when you would not use one.

*Intermediate · Iterators, generators and context managers*

**Follow-up questions**

- How does `yield from` help?
- How would you batch a generator?
- How do you shuffle data that does not fit in memory?

**Scenario:** You must clean a 60 GB JSON Lines file on a laptop with 16 GB of memory. Describe the pipeline and how you would report progress and rejected rows.

## 6. Explain the GIL and its practical effect on AI workloads.

*Intermediate · Async and concurrency*

**Follow-up questions**

- Why do data loader workers use processes?
- What is the cost of moving data between processes?
- How would you prove that the GIL is your bottleneck?

**Scenario:** GPU utilisation is at 30% while one CPU core is at 100%. What do you suspect, and what do you try first?

## 7. How does asyncio concurrency differ from a thread pool in a Java service?

*Intermediate · Async and concurrency*

**Follow-up questions**

- How do you limit concurrency?
- What happens to other tasks when one fails inside gather, compared with TaskGroup?
- How do you cancel a call when the client disconnects?

**Scenario:** An async gateway in front of a model provider has rising p99 latency at low CPU. List the checks you would make, in order.

## 8. How do you test code that calls an external model API?

*Intermediate · Testing, debugging and logging*

**Follow-up questions**

- Where would you patch if the client is imported by name?
- What would you record from live calls?
- How do you test streaming?

**Scenario:** The provider starts wrapping JSON in Markdown code fences and production breaks. Which test should have caught it, and which test do you add now?

## 9. Compare dataclasses, Pydantic models, TypedDict and plain dictionaries for passing structured data.

*Advanced · Object-oriented Python*

**Follow-up questions**

- When is Pydantic's coercion dangerous?
- How do frozen dataclasses help caching?
- How would you version these schemas?

**Scenario:** An LLM returns {"amount": "1,200"} for a float field. Where should this be handled, and what should happen if it cannot be parsed?

## 10. A Python service's memory grows until it is killed. How do you investigate?

*Advanced · Performance, memory and packaging*

**Follow-up questions**

- Why can memory stay high after objects are freed?
- How does lru_cache on an instance method leak?
- What if tracemalloc shows nothing?

**Scenario:** Memory grows by 2 MB per request only on an endpoint that uploads PDFs. Outline your first hour.

## 11. Design the Python project structure for a small AI service you expect to maintain for years.

*Advanced · HTTP clients and APIs in Python*

**Follow-up questions**

- Where would notebooks live?
- How do you stop circular imports?
- What would you deliberately not abstract yet?

**Scenario:** You inherit a 2,000-line notebook in production. Describe the first three refactoring steps and how you keep behaviour unchanged.
