# Answer key — Module 01: Python Programming for AI Engineering

## Question 1: D

*What does CPython do with your source file before executing it?*

Knowing the source is compiled to bytecode first explains why syntax errors appear before any output and why imported modules leave .pyc files behind.

- **A** is wrong. Only Jython does that, and it is a separate implementation.
- **B** is wrong. A syntax error on the last line stops the whole file from starting, which shows the file is compiled first.
- **C** is wrong. That describes C, Rust or GraalVM native images. CPython's optional JIT only compiles hot traces while running.
- **D** is correct. CPython parses source into an AST and compiles that to bytecode for its virtual machine.

## Question 2: D

*A package installs without errors, but a notebook still reports ModuleNotFoundError. Which check finds the cause fastest?*

Environment mismatch is the most common setup failure in AI work. Confirm which interpreter is running before changing anything else.

- **A** is wrong. The kernel chooses its interpreter from its kernel spec, not from a refreshed PATH.
- **B** is wrong. This installs again into the same wrong environment.
- **C** is wrong. Stale bytecode does not cause missing modules; Python recompiles when the source changes.
- **D** is correct. If the paths differ, the package went into another environment.

## Question 3: C

*What does this program print?*

In-place operators on mutable objects change the shared object. The same expression on a tuple or string rebinds the name instead.

- **A** is wrong. This would need += to build a new list, which is what b = b + [3] does.
- **B** is wrong. If both names refer to one object, a must show the change.
- **C** is correct. For lists += mutates in place through __iadd__, and both names refer to the same object.
- **D** is wrong. No rebinding to a different object takes place.

## Question 4: A, C

*Which expressions evaluate to True? (Select all that apply)*

These four rules cause silent data bugs: booleans counted as ints, negative floor division, float equality and NaN comparison.

- **A** is correct. bool is a subclass of int, which can cause surprises when validating numeric input.
- **B** is wrong. NaN compares unequal to everything, including itself. Use math.isnan.
- **C** is correct. Floor division rounds toward negative infinity.
- **D** is wrong. Binary floating point makes the sum differ in the last bits.

## Question 5: D

*You need to remove the suffix ".json" from many file names. Which call is correct for every name?*

Pick the method whose definition matches the intent. The others work on friendly input and corrupt the rest.

- **A** is wrong. It cuts five characters even from names without the suffix.
- **B** is wrong. This also removes the text from the middle of a name such as "a.json.bak".
- **C** is wrong. strip treats its argument as a set of characters, so "jason.json" loses far more than the suffix.
- **D** is correct. It removes the exact suffix once and leaves other names unchanged.

## Question 6: B

*Which statement creates a 3×3 grid whose rows can be modified independently?*

Sequence repetition copies references, not objects. The bug appears as an entire column changing at once.

- **A** is wrong. This repeats a reference to one inner list three times, so changing one row changes all.
- **B** is correct. The comprehension evaluates [0] * 3 once per row, creating three separate lists.
- **C** is wrong. All three entries reference the same row.
- **D** is wrong. Copying the outer list still leaves three references to one inner list.

## Question 7: B

*You deduplicate document ids with list(set(ids)) and the order differs between runs. What is the best fix if first-seen order matters?*

Hash randomisation for strings makes set order vary per process. Use dict.fromkeys when order carries meaning.

- **A** is wrong. This gives a stable order but replaces arrival order with alphabetical order.
- **B** is correct. Dictionaries preserve insertion order, so the first occurrence of each id keeps its position.
- **C** is wrong. frozenset is immutable but just as unordered.
- **D** is wrong. Sorting before building the set has no effect on set iteration order.

## Question 8: C

*Which object can be used as a dictionary key?*

Hashability is recursive for tuples. Frozen dataclasses with hashable fields are another good composite key.

- **A** is wrong. Lists are mutable and define no hash.
- **B** is wrong. The tuple contains a list, so hashing it raises TypeError.
- **C** is correct. A tuple of hashable elements is hashable.
- **D** is wrong. Dictionaries are mutable and unhashable.

## Question 9: B

*What does the else block of a for loop do?*

Read it as "no break". If a search breaks on success, else handles failure without a flag variable.

- **A** is wrong. That describes an if/else inside the loop body.
- **B** is correct. This makes it a compact "not found" branch for searches.
- **C** is wrong. Exceptions skip it; except handles those.
- **D** is wrong. It does run for an empty iterable, but also after any full pass.

## Question 10: B

*What does this program print?*

Default values are evaluated at definition time. Use bucket=None and create the list inside the function.

- **A** is wrong. Mutable defaults are legal, which is why the bug goes unnoticed.
- **B** is correct. The default list is created once when def runs and is shared by later calls.
- **C** is wrong. This would need a new list per call, the effect you get from a None default.
- **D** is wrong. append adds the item itself, not the previous return value.

## Question 11: D

*Why should a decorator apply functools.wraps to its inner wrapper function?*

Without wraps every decorated function appears to be called "wrapper", which breaks introspection-based frameworks in confusing ways.

- **A** is wrong. wraps copies attributes and has no effect on speed.
- **B** is wrong. Exception handling must be written explicitly in the wrapper.
- **C** is wrong. That needs an extra enclosing function that receives the arguments.
- **D** is correct. Documentation, debuggers and frameworks that inspect functions, such as FastAPI and pytest, rely on that metadata.

## Question 12: A

*A parameter is annotated count: int and a caller passes "5". What happens in plain Python?*

Type hints are valuable only when something reads them. Run a checker in CI and validate at system boundaries.

- **A** is correct. Annotations are stored as metadata and not enforced by the interpreter.
- **B** is wrong. The caller's value is unknown at import time.
- **C** is wrong. There is no runtime check for ordinary annotations.
- **D** is wrong. Conversion happens only in libraries such as Pydantic, where you opt in.

## Question 13: B

*Two instances of this class are created and one calls add("x"). What does the other instance's tags contain?*

Assigning to self.tags would create an instance attribute, but mutating through self changes the shared one.

- **A** is wrong. The attribute is a list; append returning None does not change it.
- **B** is correct. tags is a class attribute, so both instances share a single list object.
- **C** is wrong. This needs a per-instance list created in __init__.
- **D** is wrong. Instance lookup falls back to the class, so the attribute is found.

## Question 14: A

*Why does calling model(x) work on a PyTorch module even though model is an object and not a function?*

Special methods connect your classes to language syntax. Calling forward directly would skip registered hooks.

- **A** is correct. Any instance whose class defines __call__ can be called like a function.
- **B** is wrong. No such conversion exists.
- **C** is wrong. Python gives no special meaning to the name forward.
- **D** is wrong. No patching is involved; this is the standard data model.

## Question 15: B

*You write gen = (clean(l) for l in lines), then call sum(1 for _ in gen) and afterwards loop over gen. What does the loop see?*

Silent emptiness is the danger. Materialise to a list if it fits in memory, or recreate the generator for a second pass.

- **A** is wrong. An exhausted generator simply raises StopIteration, so the loop ends silently.
- **B** is correct. Generators are single-use iterators.
- **C** is wrong. This is true of a list, which can be iterated repeatedly.
- **D** is wrong. Generators do not keep the last yielded value for reuse.

## Question 16: C

*Which option best explains why `except Exception: pass` around a record parser is harmful in a data pipeline?*

Catch the specific expected exception, count the rejects, keep samples of them and fail the run when the reject rate passes a threshold.

- **A** is wrong. Entering a try block costs almost nothing in modern CPython.
- **B** is wrong. finally runs regardless of the except clause.
- **C** is correct. Every failure looks like a skipped record, so metrics degrade with no visible cause.
- **D** is wrong. KeyboardInterrupt derives from BaseException and is not caught here; a bare except would catch it.

## Question 17: C

*billing.py contains "from gateway import charge". Which target must a test patch so that billing uses the fake?*

Patch where a name is used, not where it is defined. If billing used "import gateway" and gateway.charge(...), patching gateway.charge would work.

- **A** is wrong. Patching the source module leaves billing's existing reference untouched.
- **B** is wrong. This changes only the test's own namespace.
- **C** is correct. The from-import created a separate name in billing, and that name is looked up at call time.
- **D** is wrong. charge is not a built-in, so lookup never gets there.

## Question 18: C

*An async API handler calls a blocking SDK that takes 3 seconds. What is the effect on other requests served by the same event loop, and the simplest fix?*

One blocking call in a hot path turns a concurrent server into a sequential one. It usually appears as high latency with low CPU.

- **A** is wrong. A plain function result is not awaitable, and the blocking has already happened by then.
- **B** is wrong. async def gives cooperative concurrency, not parallel execution.
- **C** is correct. Blocking code never yields to the loop. A thread keeps the loop free while the call waits.
- **D** is wrong. Changing the keyword does not make the inner network call non-blocking.

## Question 19: B, C

*Which workloads benefit from a process pool rather than asyncio on a standard GIL build? (Select all that apply)*

Classify the bottleneck first. Waiting suits async or threads, while Python bytecode execution suits processes or native code.

- **A** is wrong. This is I/O-bound and needs low latency, not extra CPU.
- **B** is correct. Independent CPU-bound work is an ideal case for processes.
- **C** is correct. Separate processes have separate interpreters, so cores are used in parallel.
- **D** is wrong. The time is spent waiting, which asyncio handles with far less overhead.

## Question 20: A

*What is the main benefit of the src layout for a Python package?*

A flat layout can pass every test locally and still ship a wheel that lacks a subpackage.

- **A** is correct. The project root no longer shadows the installed distribution on sys.path.
- **B** is wrong. Import speed is not meaningfully affected.
- **C** is wrong. Build metadata is still required.
- **D** is wrong. Flat layouts are supported too.

## Question 21: D

*A FastAPI endpoint declares a Pydantic body with text: str = Field(min_length=1). A client sends {"text": ""}. What happens?*

Declarative validation at the boundary keeps handler code free of defensive checks and documents the contract in OpenAPI.

- **A** is wrong. Validation does not convert an empty string to None.
- **B** is wrong. Validation errors have a built-in handler that returns 422.
- **C** is wrong. Constraints are enforced, not advisory.
- **D** is correct. Request validation happens before the path operation is called.

## Question 22: A

*Which retry policy is appropriate for calls to a rate-limited model API?*

Also honour a Retry-After header when present, and cap the total time against the caller's own deadline.

- **A** is correct. It covers transient failures, spreads the retries and bounds total waiting.
- **B** is wrong. Most 4xx errors are deterministic; 429 is the notable exception.
- **C** is wrong. Generating text again is usually safe. For side effects, use idempotency keys rather than refusing to retry.
- **D** is wrong. Immediate retries amplify overload, and retrying 400 or 401 can never succeed.
