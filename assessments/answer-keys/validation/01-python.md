# Validation answers — Module 01: Python Programming for AI Engineering

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Python fundamentals

### How Python runs

1. *Explain:* What happens between typing `python app.py` and seeing output?

   **Expected:** CPython parses the source to an AST, compiles it to bytecode, then the interpreter loop executes that bytecode. Imported modules have their bytecode cached as .pyc; the entry script itself is normally not cached.

2. *Do:* Create `hello.py` with a `main()` function and a `__name__` guard. Run it directly, then import it from the REPL.

   **Expected:** Running directly prints the output. Importing prints nothing, because `__name__` is then "hello", not "__main__".

### Installing and isolating Python

1. *Explain:* Why is `python -m pip install x` safer than `pip install x`?

   **Expected:** It guarantees the package goes into the interpreter you named. A bare `pip` on PATH may belong to a different interpreter or environment.

2. *Do:* Create a virtual environment, install `numpy`, record the exact version in requirements.txt, delete the environment and recreate it from the file.

   **Expected:** The recreated environment imports numpy and `numpy.__version__` matches the pinned version.

3. *Apply:* A teammate says "it works in the terminal but not in the notebook". What do you check first?

   **Expected:** Compare `sys.executable` in both. The notebook kernel is almost certainly using a different environment.

### Workspace and imports

1. *Explain:* Why is notebook execution order a source of bugs?

   **Expected:** The kernel keeps state from every executed cell, including deleted or edited ones. A notebook can appear to work but fail when run top to bottom in a fresh kernel.

2. *Do:* Create a package `textkit/` with `clean.py` and `count.py`, where `count.py` imports from `clean.py`. Run it with `python -m textkit.count`.

   **Expected:** The module runs. Running `python textkit/count.py` with a relative import fails with "attempted relative import with no known parent package".

## 2. Variables and data types

### Names, objects and typing

1. *Explain:* What is the difference between dynamic typing and weak typing?

   **Expected:** Dynamic means types belong to values and are checked at runtime. Weak means implicit coercion between unrelated types. Python is dynamic but strong: `"1" + 1` raises TypeError.

2. *Do:* Run `a = [1]; b = a; b.append(2)` and print `a` and `a is b`.

   **Expected:** `[1, 2]` and `True`. Both names reference the same list object.

### Numbers, booleans and None

1. *Explain:* Why does `0.1 + 0.2 == 0.3` evaluate to False, and how do you compare safely?

   **Expected:** Neither 0.1 nor 0.2 has an exact binary representation, so the sum differs in the last bits. Use `math.isclose` with suitable tolerances.

2. *Do:* Evaluate `-7 // 2`, `-7 % 2`, `int(-3.9)` and `True + True`.

   **Expected:** `-4`, `1`, `-3`, `2`. Floor division rounds toward negative infinity while int() truncates toward zero.

### Mutability and copying

1. *Explain:* Why should you compare to None with `is None` rather than `== None`?

   **Expected:** None is a singleton so identity is exact, while `==` can be overridden. With NumPy arrays or DataFrames `== None` returns an elementwise result instead of a bool.

2. *Do:* Make a shallow and a deep copy of `[[1], [2]]`, then append 9 to the first inner list of the original.

   **Expected:** The shallow copy shows `[[1, 9], [2]]` because inner lists are shared. The deep copy stays `[[1], [2]]`.

## 3. Strings

### Creating and reading strings

1. *Explain:* Why is building a large string with `+=` in a loop discouraged?

   **Expected:** Strings are immutable so each concatenation may copy the whole accumulated value, giving quadratic work. Collect parts in a list and join once.

2. *Do:* For `s = "embedding"`, produce the first three characters, the last three, and the reverse using slices only.

   **Expected:** `emb`, `ing`, `gniddebme` from `s[:3]`, `s[-3:]`, `s[::-1]`.

### String methods

1. *Explain:* Why is `"archive.tar.gz".strip(".gz")` not a safe way to remove a suffix?

   **Expected:** strip removes any of the given characters from both ends, not a literal suffix. Use `removesuffix(".gz")`.

2. *Do:* Turn `"  Name:  Aisha Khan  "` into the tuple `("name", "Aisha Khan")`.

   **Expected:** `k, _, v = s.partition(":")` then `(k.strip().lower(), v.strip())`.

### Formatting and Unicode

1. *Explain:* What is the difference between `str` and `bytes`?

   **Expected:** str is a sequence of Unicode code points; bytes is a sequence of integers 0–255. You encode str to bytes and decode bytes to str with a named encoding.

2. *Do:* Print 1234567.891 as `1,234,567.89`, 0.1234 as `12.3%` and 7 as `007` using f-strings.

   **Expected:** `f"{1234567.891:,.2f}"`, `f"{0.1234:.1%}"`, `f"{7:03d}"`.

3. *Apply:* Two visually identical names fail an equality check. What is the likely cause and fix?

   **Expected:** They use different code point sequences, such as a composed versus decomposed accent. Normalise both with `unicodedata.normalize("NFC", s)` before comparing.

## 4. Collections

### Lists

1. *Explain:* What is the difference between `list.sort()` and `sorted()`?

   **Expected:** sort() orders in place, works only on lists and returns None. sorted() accepts any iterable and returns a new list. Both are stable and accept key and reverse.

2. *Do:* From `["a1","b22","c3"]` build a list of the numeric parts as ints for items longer than 2 characters.

   **Expected:** `[int(x[1:]) for x in items if len(x) > 2]` gives `[22]`.

### Tuples

1. *Explain:* What is a tuple, and when is it a better choice than a list?

   **Expected:** An ordered immutable sequence. Prefer it for fixed-size heterogeneous records, multiple return values and hashable composite keys. Prefer a list for homogeneous data that grows or changes.

2. *Do:* Unpack `(3, 224, 224, "rgb")` into `channels`, a list of the middle values, and `mode`. Then try to assign to element 0.

   **Expected:** `channels, *size, mode = t` gives `3`, `[224, 224]`, `"rgb"`. The assignment raises TypeError.

3. *Apply:* Is `([1, 2], 3)` hashable?

   **Expected:** No. A tuple is hashable only if every element is. Calling hash() raises TypeError because the list inside is unhashable.

### Sets

1. *Explain:* Why does deduplicating with `list(set(items))` sometimes break a pipeline?

   **Expected:** Sets do not preserve order and string hashing is randomised between processes, so the result order can change per run. Use `list(dict.fromkeys(items))` to keep first-seen order.

2. *Do:* Given train ids `{1,2,3,4}` and test ids `{4,5}`, detect leakage and list ids only in train.

   **Expected:** `train & test` gives `{4}`; `train - test` gives `{1, 2, 3}`.

### Dictionaries

1. *Explain:* What makes an object usable as a dictionary key?

   **Expected:** It must be hashable: it needs `__hash__` that stays constant during its lifetime and is consistent with `__eq__`, so equal objects hash equally.

2. *Do:* Count word frequency in `"to be or not to be"` with a plain dict, then with Counter, and print the top two.

   **Expected:** `{'to': 2, 'be': 2, 'or': 1, 'not': 1}`; `Counter(...).most_common(2)` gives `[('to', 2), ('be', 2)]`.

### Choosing and specialising collections

1. *Explain:* Which collection would you use for a first-in-first-out buffer and why not a list?

   **Expected:** `collections.deque`. It pops from the left in O(1), while `list.pop(0)` shifts every remaining element in O(n).

2. *Apply:* You must keep the 10 highest scores from a stream of 50 million. What do you use?

   **Expected:** A min-heap of size 10 (`heapq.nlargest` or a manual heap). Memory stays constant and work is O(n log 10).

## 5. Control flow

### Conditions

1. *Explain:* What does `x = value or default` do, and when is it wrong?

   **Expected:** It returns value if truthy, else default. It is wrong when 0, an empty string or an empty list are legitimate values; test `is None` instead.

2. *Do:* Write a function returning "cold", "mild" or "hot" for t<10, 10–25 inclusive, >25 using a chained comparison.

   **Expected:** `"cold" if t < 10 else "mild" if 10 <= t <= 25 else "hot"`; 10 and 25 both give "mild".

### Loops

1. *Explain:* When does the `else` block of a for loop run?

   **Expected:** When the loop finishes without hitting `break`. It suits searches where the else handles "not found".

2. *Do:* Loop over names and scores together, numbering from 1, and fail loudly if lengths differ.

   **Expected:** `for i, (n, s) in enumerate(zip(names, scores, strict=True), start=1):` raises ValueError on mismatched lengths.

## 6. Functions

### Defining and calling

1. *Explain:* Why does `def add(x, bucket=[])` misbehave?

   **Expected:** Defaults are evaluated once at definition time, so every call without bucket shares one list. Default to None and create the list inside.

2. *Do:* Write `describe(name, /, *tags, sep=", ", **meta)` and call it with two tags and one metadata key.

   **Expected:** name is positional-only, tags arrive as a tuple, sep is keyword-only and extra keywords land in the meta dict.

### Scope and closures

1. *Explain:* Why does `[lambda: i for i in range(3)]` return functions that all give 2?

   **Expected:** Closures capture the variable, not its value at creation. By call time i is 2. Bind early with a default: `lambda i=i: i`.

2. *Do:* Write `make_counter()` returning a function that increments on each call.

   **Expected:** Use an inner function with `nonlocal count`. Two counters keep independent state.

### Functional tools and decorators

1. *Explain:* What does `@timer` above a function definition do?

   **Expected:** It rebinds the name to the result of `timer(func)`. The wrapper runs in place of the original and normally calls it inside.

2. *Do:* Write a `retry(times)` decorator that re-runs a function on exception and re-raises after the last attempt.

   **Expected:** A function succeeding on the third call returns normally with `retry(3)` and raises with `retry(2)`. `wraps` preserves the original name.

### Type hints and docstrings

1. *Explain:* What happens at runtime if you pass a str to a parameter annotated `int`?

   **Expected:** Nothing by default. Annotations are metadata. A static checker reports it, or a library such as Pydantic enforces it where you opt in.

2. *Do:* Annotate a function that takes any iterable of strings and returns a mapping from word to count, then run a type checker over a wrong call.

   **Expected:** `def count(words: Iterable[str]) -> dict[str, int]`. The checker flags a call such as `count([1, 2])`.

## 7. Object-oriented Python

### Classes and objects

1. *Explain:* What happens when a class attribute is a list and instances append to it?

   **Expected:** All instances share the one list, so a change through one appears in every other. Create per-instance lists in `__init__` or with `field(default_factory=list)`.

2. *Do:* Write a `Vector` class with a `from_string("1,2,3")` class method and a useful `__repr__`.

   **Expected:** `Vector.from_string("1,2,3")` prints as `Vector([1.0, 2.0, 3.0])`.

### Inheritance and abstraction

1. *Explain:* How does Python enforce private attributes?

   **Expected:** It does not. A single underscore signals "internal" by convention; a double underscore triggers name mangling to avoid subclass clashes, not to provide security.

2. *Do:* Define an abstract `Embedder` with `embed(text)`, and try to instantiate it and an incomplete subclass.

   **Expected:** Both raise TypeError naming the missing abstract method. A subclass that implements `embed` works.

### The data model

1. *Explain:* What does `@dataclass(frozen=True)` give you over a plain class?

   **Expected:** Generated `__init__`, `__repr__` and `__eq__`, blocked attribute assignment, and a generated `__hash__`, which makes instances usable as keys when all fields are hashable.

2. *Do:* Implement a `Dataset` class with `__len__` and `__getitem__`, then use `len(ds)`, `ds[0]` and a for loop over it.

   **Expected:** All three work. Iteration falls back to calling `__getitem__` with 0, 1, 2… until IndexError.

## 8. Iterators, generators and context managers

### Iterators and generators

1. *Explain:* What is the memory difference between `[f(x) for x in data]` and `(f(x) for x in data)`?

   **Expected:** The list holds every result at once. The generator holds only its suspended state and produces one value at a time, but can be consumed only once.

2. *Do:* Write `batches(iterable, n)` that yields lists of up to n items from any iterable, including a generator.

   **Expected:** `list(batches(range(5), 2))` gives `[[0, 1], [2, 3], [4]]`.

### Context managers

1. *Explain:* Why use `with open(...)` instead of calling close() yourself?

   **Expected:** `__exit__` runs even if the body raises or returns early, so the handle is always released.

2. *Do:* Write a `timer(label)` context manager that prints elapsed time even when the block raises.

   **Expected:** Put the print in a `finally` block around `yield`. Raising inside still prints, then propagates.

## 9. Errors, files and data formats

### Exceptions

1. *Explain:* What is the purpose of `else` in a try statement?

   **Expected:** It runs only if the try body raised nothing. It keeps the guarded region small so you do not catch exceptions from code you did not mean to protect.

2. *Do:* Write `parse_price(text)` that raises a custom `PriceError` chained from the original ValueError.

   **Expected:** `raise PriceError(text) from exc` shows both tracebacks joined by "The above exception was the direct cause".

### Files and paths

1. *Explain:* Why specify `encoding="utf-8"` explicitly?

   **Expected:** The default can depend on platform and locale. On Windows older defaults use a legacy code page, so the same file decodes differently or fails.

2. *Do:* Count lines in every `.log` file below a folder without loading any file fully.

   **Expected:** `sum(1 for _ in open(p, encoding="utf-8"))` per path from `Path(root).rglob("*.log")`, ideally inside a with block.

### JSON, CSV and regular expressions

1. *Explain:* Why is JSON Lines preferred over one large JSON array for datasets?

   **Expected:** Each line is an independent record, so files can be streamed, appended, split and partially recovered. A JSON array must be parsed as a whole.

2. *Do:* Extract the date and level from `2027-01-05 ERROR timeout` with named groups.

   **Expected:** `re.match(r"(?P<date>\d{4}-\d\d-\d\d) (?P<level>[A-Z]+)", s)` gives `date='2027-01-05'`, `level='ERROR'`.

## 10. Testing, debugging and logging

### Testing with pytest

1. *Explain:* Your module does `from client import fetch`. Why does patching `client.fetch` have no effect?

   **Expected:** Your module holds its own reference to the function. Patch the name where it is used, such as `mymodule.fetch`.

2. *Do:* Write one parametrised test covering an empty list, one value and negative values for a `mean` function, with the empty case raising ValueError.

   **Expected:** Three passing cases; the raising case uses `pytest.raises(ValueError)`.

### Debugging and logging

1. *Explain:* Why prefer `logging` over `print` in a service?

   **Expected:** Levels, per-module control, timestamps, structured output and routing to handlers, all configurable without editing call sites.

2. *Do:* Set a breakpoint inside a loop that triggers only when `i == 50`, and inspect a variable.

   **Expected:** Either `if i == 50: breakpoint()` or a conditional breakpoint in the IDE. `p name` prints the value in pdb.

## 11. Async and concurrency

### Async programming

1. *Explain:* What happens if you call `time.sleep(5)` inside a coroutine?

   **Expected:** The whole event loop stops for five seconds, so every other task stalls. Use `await asyncio.sleep(5)` or move blocking work to a thread.

2. *Do:* Fetch ten simulated 0.2-second calls with a maximum of five at once and measure total time.

   **Expected:** About 0.4 seconds with `asyncio.Semaphore(5)`, versus about 2 seconds sequentially.

### Threads, processes and the GIL

1. *Explain:* You have a pure-Python CPU-heavy function. Will eight threads make it about eight times faster?

   **Expected:** Not on a standard GIL build, because only one thread executes bytecode at a time. Use processes, vectorised native code or a free-threaded build.

2. *Apply:* Choose a model for: 500 HTTP calls, resizing 100,000 images in Python, reading from a blocking database driver inside an async API.

   **Expected:** asyncio; a process pool (or a library that releases the GIL with threads); `asyncio.to_thread` or a thread pool.

## 12. Performance, memory and packaging

### Memory and performance

1. *Explain:* Why does CPython need a cyclic garbage collector when it already has reference counting?

   **Expected:** Objects that reference each other never reach a count of zero. The cycle collector periodically finds unreachable groups and frees them.

2. *Do:* Profile a script and name the function with the highest cumulative time.

   **Expected:** `python -m cProfile -s cumtime script.py` lists functions sorted by cumulative time.

### Packaging and distribution

1. *Explain:* Why does the src layout catch bugs a flat layout hides?

   **Expected:** Tests must import the installed package rather than files in the working directory, so missing modules or data files in the build surface immediately.

2. *Do:* Create a package with a console command `wordcount`, install it in editable mode and run it from another folder.

   **Expected:** `[project.scripts] wordcount = "wordcount.cli:main"` makes the command available after `pip install -e .`.

## 13. HTTP clients and APIs in Python

### Calling APIs

1. *Explain:* Why is a call without an explicit timeout a production risk?

   **Expected:** A stalled peer can hold a worker or connection indefinitely. Enough stalled calls exhaust the pool and take the service down.

2. *Do:* Write `get_json(url)` with a 5-second timeout that retries twice on 5xx responses but not on 4xx.

   **Expected:** A 503, 503, 200 sequence returns data. A 404 raises immediately after one attempt.

### Building typed APIs

1. *Explain:* What happens when a FastAPI request body fails validation?

   **Expected:** FastAPI returns 422 with a structured list of errors before your function runs.

2. *Do:* Build `POST /summaries` accepting text of 1–5000 characters and returning a word count, and test the empty-text case.

   **Expected:** Valid input returns 200 with the count. Empty text returns 422 because of `min_length=1`.
