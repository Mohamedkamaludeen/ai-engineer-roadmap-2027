# Module 01 — Python Programming for AI Engineering

Learn Python from zero to the level an AI codebase demands: the data model, idiomatic collections, typed functions, generators, testing, async I/O, packaging and HTTP services.

**Stage:** Python Developer · **Milestone:** You can write, type, test, package and serve a Python program without translating from Java or TypeScript in your head.

## Learning objectives

- Explain how CPython compiles, executes and manages objects, and predict aliasing and mutability bugs
- Choose the right built-in collection and write idiomatic comprehensions, unpacking and iteration
- Design typed functions, dataclasses and small class hierarchies that read as Python rather than translated Java
- Stream data with generators and manage resources with context managers
- Test with pytest, debug with pdb and log with structure
- Use asyncio for concurrent I/O and pick correctly between async, threads and processes
- Package a project with pyproject.toml and expose it as a typed FastAPI service

## Prerequisites

- Professional experience in at least one programming language (Java, TypeScript, C#, Go or similar)
- Comfort with a terminal, Git and HTTP

## What changes for a software engineer

**You can reuse:**

- Design principles, code review habits, REST design and testing strategy transfer directly
- Streams and lambdas from Java map to comprehensions and generators; Promises map loosely to coroutines
- Spring dependency injection has a lighter counterpart in FastAPI dependencies

**You need to extend:**

- Replace compile-time safety with type hints, a static checker and tighter tests
- Replace interfaces-first design with protocols, duck typing and plain functions
- Learn the GIL: threads help I/O, not pure-Python CPU work, which is why AI code leans on NumPy, native kernels and processes
- Environments are per project; there is no global classpath or node_modules lookup to fall back on

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Python fundamentals

*Everything later runs inside an interpreter and an environment. Most beginner AI setup failures are environment failures, not code failures.*

#### How Python runs `Core`

- [ ] What Python is and how it executes
- [ ] CPython, bytecode and the interpreter loop
- [ ] `.pyc` files and `__pycache__`
- [ ] Python versions and yearly release cadence
- [ ] Interpreted vs compiled trade-offs compared with the JVM
- [ ] The Python interpreter binary and `sys.executable`
- [ ] The Python shell (REPL)
- [ ] Running Python scripts
- [ ] Running modules with `python -m`
- [ ] The `if __name__ == "__main__"` guard
- [ ] Alternative runtimes: PyPy and free-threaded builds `Optional`

**Validate yourself:**

1. *Explain:* What happens between typing `python app.py` and seeing output?
2. *Do:* Create `hello.py` with a `main()` function and a `__name__` guard. Run it directly, then import it from the REPL.

#### Installing and isolating Python `Core`

- [ ] Python installation on Windows, macOS and Linux
- [ ] Managing several Python versions on one machine
- [ ] Virtual environments with `venv`
- [ ] Activating and deactivating an environment
- [ ] What an environment actually contains
- [ ] pip
- [ ] Package installation and version specifiers
- [ ] requirements.txt
- [ ] pyproject.toml
- [ ] Lock files and reproducible installs
- [ ] Fast resolvers such as uv `Important`
- [ ] Conda and when native dependencies justify it `Optional`
- [ ] Diagnosing "module not found" with `sys.path` and `python -m pip`

**Validate yourself:**

1. *Explain:* Why is `python -m pip install x` safer than `pip install x`?
2. *Do:* Create a virtual environment, install `numpy`, record the exact version in requirements.txt, delete the environment and recreate it from the file.
3. *Apply:* A teammate says "it works in the terminal but not in the notebook". What do you check first?

#### Workspace and imports `Core`

- [ ] VS Code Python setup and interpreter selection
- [ ] Jupyter Notebook setup
- [ ] Notebook kernels and hidden state
- [ ] When to use a notebook and when to use a module
- [ ] Import system
- [ ] Absolute and relative imports
- [ ] Packages and `__init__.py`
- [ ] Import side effects and circular imports
- [ ] Python documentation and `help()`
- [ ] `dir()` for exploration
- [ ] PEP 8 and automatic formatting
- [ ] Linting with Ruff or an equivalent `Important`

**Validate yourself:**

1. *Explain:* Why is notebook execution order a source of bugs?
2. *Do:* Create a package `textkit/` with `clean.py` and `count.py`, where `count.py` imports from `clean.py`. Run it with `python -m textkit.count`.

### 2. Variables and data types

*Python variables are names bound to objects. Getting this model right prevents the aliasing bugs that corrupt datasets and training runs.*

#### Names, objects and typing `Core`

- [ ] Variables as name bindings
- [ ] Naming conventions (snake_case, PascalCase, UPPER_CASE)
- [ ] Dynamic typing
- [ ] Strong typing vs dynamic typing
- [ ] Rebinding a name
- [ ] Multiple assignment and swapping
- [ ] Object identity with `id()`
- [ ] Reference semantics when passing arguments
- [ ] type()
- [ ] isinstance()
- [ ] Type checking at runtime vs statically

**Validate yourself:**

1. *Explain:* What is the difference between dynamic typing and weak typing?
2. *Do:* Run `a = [1]; b = a; b.append(2)` and print `a` and `a is b`.

#### Numbers, booleans and None `Core`

- [ ] int and arbitrary precision
- [ ] float and IEEE 754 rounding
- [ ] complex `Optional`
- [ ] bool as a subclass of int
- [ ] None as a singleton
- [ ] Integer division and modulo with negatives
- [ ] `**` and `pow()`
- [ ] Comparing floats with `math.isclose`
- [ ] `float("nan")` and infinity
- [ ] Decimal for money `Important`
- [ ] Type conversion with int(), float(), str(), bool()
- [ ] Numeric literals with underscores

**Validate yourself:**

1. *Explain:* Why does `0.1 + 0.2 == 0.3` evaluate to False, and how do you compare safely?
2. *Do:* Evaluate `-7 // 2`, `-7 % 2`, `int(-3.9)` and `True + True`.

#### Mutability and copying `Core`

- [ ] Mutable vs immutable objects
- [ ] Immutable types: int, float, str, tuple, frozenset, bytes
- [ ] Mutable types: list, dict, set, most class instances
- [ ] Aliasing
- [ ] Shallow copy vs deep copy
- [ ] `copy.copy` and `copy.deepcopy`
- [ ] Equality (`==`) vs identity (`is`)
- [ ] Small-integer and string interning as an implementation detail
- [ ] In-place operators on mutable vs immutable objects

**Validate yourself:**

1. *Explain:* Why should you compare to None with `is None` rather than `== None`?
2. *Do:* Make a shallow and a deep copy of `[[1], [2]]`, then append 9 to the first inner list of the original.

### 3. Strings

*Text is the raw material of LLM work. Fluent string handling and a correct Unicode model are daily requirements.*

#### Creating and reading strings `Core`

- [ ] String creation with single, double and triple quotes
- [ ] Indexing
- [ ] Slicing with start, stop and step
- [ ] Negative indexing
- [ ] String immutability
- [ ] Escape characters
- [ ] Raw strings
- [ ] Multiline strings
- [ ] String concatenation cost and `"".join()`
- [ ] `len()` and iteration over characters
- [ ] Membership with `in`

**Validate yourself:**

1. *Explain:* Why is building a large string with `+=` in a loop discouraged?
2. *Do:* For `s = "embedding"`, produce the first three characters, the last three, and the reverse using slices only.

#### String methods `Core`

- [ ] String methods overview
- [ ] split()
- [ ] join()
- [ ] strip(), lstrip() and rstrip()
- [ ] replace()
- [ ] find() vs index()
- [ ] startswith() and endswith() with tuples
- [ ] lower(), upper() and casefold()
- [ ] partition()
- [ ] splitlines()
- [ ] removeprefix() and removesuffix()
- [ ] isdigit(), isalpha() and their Unicode surprises `Important`
- [ ] `str.translate` for bulk replacement `Important`

**Validate yourself:**

1. *Explain:* Why is `"archive.tar.gz".strip(".gz")` not a safe way to remove a suffix?
2. *Do:* Turn `"  Name:  Aisha Khan  "` into the tuple `("name", "Aisha Khan")`.

#### Formatting and Unicode `Core`

- [ ] String formatting options
- [ ] f-strings
- [ ] Format specifiers for width, alignment, precision and thousands
- [ ] The `=` debug specifier
- [ ] Unicode code points vs bytes
- [ ] UTF-8 encoding and decoding
- [ ] `encode()` and `decode()` error handlers
- [ ] Unicode normalisation (NFC and NFKC) `Important`
- [ ] Why character count differs from token count `Important`
- [ ] `bytes` and `bytearray` `Important`

**Validate yourself:**

1. *Explain:* What is the difference between `str` and `bytes`?
2. *Do:* Print 1234567.891 as `1,234,567.89`, 0.1234 as `12.3%` and 7 as `007` using f-strings.
3. *Apply:* Two visually identical names fail an equality check. What is the likely cause and fix?

### 4. Collections

*Choosing the right collection decides whether a preprocessing step takes seconds or hours.*

#### Lists `Core`

- [ ] List creation
- [ ] List indexing
- [ ] List slicing and slice assignment
- [ ] List methods (append, extend, insert, remove, pop, sort, reverse)
- [ ] `sort()` vs `sorted()` with `key`
- [ ] List comprehensions
- [ ] Conditional comprehensions
- [ ] Nested lists
- [ ] List copying
- [ ] The `[[0] * n] * m` aliasing trap
- [ ] Amortised cost of append vs insert at the front
- [ ] `del` and slicing to remove items

**Validate yourself:**

1. *Explain:* What is the difference between `list.sort()` and `sorted()`?
2. *Do:* From `["a1","b22","c3"]` build a list of the numeric parts as ints for items longer than 2 characters.

#### Tuples `Core`

- [ ] Tuple creation, including the one-element comma
- [ ] Tuple indexing
- [ ] Tuple packing
- [ ] Tuple unpacking
- [ ] Star unpacking
- [ ] Tuple immutability
- [ ] Tuple methods (count, index)
- [ ] Named tuples
- [ ] Tuples holding mutable objects
- [ ] Tuples as dictionary keys
- [ ] When to use tuples rather than lists

**Validate yourself:**

1. *Explain:* What is a tuple, and when is it a better choice than a list?
2. *Do:* Unpack `(3, 224, 224, "rgb")` into `channels`, a list of the middle values, and `mode`. Then try to assign to element 0.
3. *Apply:* Is `([1, 2], 3)` hashable?

#### Sets `Core`

- [ ] Set creation and why `{}` is a dict
- [ ] Set operations
- [ ] Union
- [ ] Intersection
- [ ] Difference
- [ ] Symmetric difference
- [ ] Subset and superset tests
- [ ] Set comprehensions
- [ ] add(), discard() and remove()
- [ ] Average O(1) membership tests
- [ ] frozenset
- [ ] Unordered iteration and reproducibility

**Validate yourself:**

1. *Explain:* Why does deduplicating with `list(set(items))` sometimes break a pipeline?
2. *Do:* Given train ids `{1,2,3,4}` and test ids `{4,5}`, detect leakage and list ids only in train.

#### Dictionaries `Core`

- [ ] Dictionary creation
- [ ] Keys and values
- [ ] Dictionary methods (get, setdefault, update, pop, items)
- [ ] Guaranteed insertion order
- [ ] Dictionary comprehensions
- [ ] Nested dictionaries
- [ ] Merging with `|`
- [ ] Hashability
- [ ] Iterating safely while modifying
- [ ] Missing keys: `[]` vs `get` vs `defaultdict`
- [ ] `Counter`
- [ ] Dictionary views

**Validate yourself:**

1. *Explain:* What makes an object usable as a dictionary key?
2. *Do:* Count word frequency in `"to be or not to be"` with a plain dict, then with Counter, and print the top two.

#### Choosing and specialising collections `Important`

- [ ] Choosing the correct collection
- [ ] `deque` for queues and sliding windows
- [ ] `heapq` for top-k
- [ ] `ChainMap` for layered configuration `Optional`
- [ ] `array` and why NumPy replaces it `Optional`
- [ ] Time complexity of common operations
- [ ] Memory overhead of Python objects
- [ ] Immutable defaults with `MappingProxyType` `Optional`

**Validate yourself:**

1. *Explain:* Which collection would you use for a first-in-first-out buffer and why not a list?
2. *Apply:* You must keep the 10 highest scores from a stream of 50 million. What do you use?

### 5. Control flow

*Python loops over items, not indexes. Idiomatic control flow is shorter and removes whole classes of off-by-one errors.*

#### Conditions `Core`

- [ ] if
- [ ] elif
- [ ] else
- [ ] Nested conditions and early returns
- [ ] Comparison operators
- [ ] Chained comparisons
- [ ] Logical operators
- [ ] Short-circuit evaluation and returned values
- [ ] Membership operators
- [ ] Identity operators
- [ ] Truthy and falsy values
- [ ] Conditional expressions
- [ ] Structural pattern matching with `match` `Important`

**Validate yourself:**

1. *Explain:* What does `x = value or default` do, and when is it wrong?
2. *Do:* Write a function returning "cold", "mild" or "hot" for t<10, 10–25 inclusive, >25 using a chained comparison.

#### Loops `Core`

- [ ] for loops over any iterable
- [ ] while loops
- [ ] range() including step and negative ranges
- [ ] enumerate() with a start value
- [ ] zip() and `strict=True`
- [ ] break
- [ ] continue
- [ ] pass
- [ ] Loop else
- [ ] Nested loops and when to flatten them
- [ ] Iterating dictionaries with items()
- [ ] `reversed()` and `sorted()` in loops
- [ ] The walrus operator `:=` `Important`

**Validate yourself:**

1. *Explain:* When does the `else` block of a for loop run?
2. *Do:* Loop over names and scores together, numbering from 1, and fail loudly if lengths differ.

### 6. Functions

*Functions are objects. Passing, wrapping and returning them underpins decorators, callbacks, data pipelines and every AI framework.*

#### Defining and calling `Core`

- [ ] Function definitions
- [ ] Parameters vs arguments
- [ ] Positional arguments
- [ ] Keyword arguments
- [ ] Default arguments
- [ ] The mutable default argument trap
- [ ] *args
- [ ] **kwargs
- [ ] Argument unpacking at the call site
- [ ] Keyword-only parameters
- [ ] Positional-only parameters `Important`
- [ ] Return values
- [ ] Multiple return values
- [ ] Implicit `None` return

**Validate yourself:**

1. *Explain:* Why does `def add(x, bucket=[])` misbehave?
2. *Do:* Write `describe(name, /, *tags, sep=", ", **meta)` and call it with two tags and one metadata key.

#### Scope and closures `Core`

- [ ] Scope and the LEGB rule
- [ ] Global and local variables
- [ ] `global` and why to avoid it
- [ ] `nonlocal`
- [ ] Closures
- [ ] Late binding in loops
- [ ] Functions as first-class objects
- [ ] Function attributes `Optional`

**Validate yourself:**

1. *Explain:* Why does `[lambda: i for i in range(3)]` return functions that all give 2?
2. *Do:* Write `make_counter()` returning a function that increments on each call.

#### Functional tools and decorators `Core`

- [ ] Lambda functions
- [ ] Higher-order functions
- [ ] `map` and `filter` vs comprehensions
- [ ] `functools.partial`
- [ ] `functools.lru_cache` and `cache`
- [ ] Decorators
- [ ] Decorators with arguments
- [ ] `functools.wraps`
- [ ] Stacking decorators
- [ ] Recursion
- [ ] Recursion limits and iterative rewrites
- [ ] `functools.reduce` `Optional`

**Validate yourself:**

1. *Explain:* What does `@timer` above a function definition do?
2. *Do:* Write a `retry(times)` decorator that re-runs a function on exception and re-raises after the last attempt.

#### Type hints and docstrings `Core`

- [ ] Type hints on parameters and returns
- [ ] `list[str]`, `dict[str, int]` and built-in generics
- [ ] Optional values and `X | None`
- [ ] `Literal`, `TypedDict` and `Final` `Important`
- [ ] `Callable`, `Iterable` and `Sequence`
- [ ] `Protocol` for structural typing `Important`
- [ ] Generics and TypeVar `Advanced`
- [ ] Static checkers such as mypy and Pyright
- [ ] Hints are not enforced at runtime
- [ ] Docstrings
- [ ] Docstring styles (Google and NumPy)

**Validate yourself:**

1. *Explain:* What happens at runtime if you pass a str to a parameter annotated `int`?
2. *Do:* Annotate a function that takes any iterable of strings and returns a mapping from word to count, then run a type checker over a wrong call.

### 7. Object-oriented Python

*You know OOP. What changes is the data model: special methods, properties, dataclasses and protocols replace much of the ceremony.*

#### Classes and objects `Core`

- [ ] Object-oriented programming in Python
- [ ] Classes
- [ ] Objects
- [ ] Constructors and `__init__`
- [ ] `self` as an explicit parameter
- [ ] Instance attributes
- [ ] Class attributes
- [ ] Shared mutable class attribute bug
- [ ] Instance methods
- [ ] Static methods
- [ ] Class methods as alternative constructors
- [ ] `__repr__` and `__str__`

**Validate yourself:**

1. *Explain:* What happens when a class attribute is a list and instances append to it?
2. *Do:* Write a `Vector` class with a `from_string("1,2,3")` class method and a useful `__repr__`.

#### Inheritance and abstraction `Core`

- [ ] Inheritance
- [ ] `super()`
- [ ] Polymorphism
- [ ] Duck typing
- [ ] Encapsulation by convention
- [ ] Name mangling with double underscore `Important`
- [ ] Abstraction
- [ ] Method overriding
- [ ] Properties
- [ ] Abstract base classes
- [ ] Composition over inheritance
- [ ] Method resolution order and multiple inheritance `Advanced`
- [ ] Mixins `Optional`

**Validate yourself:**

1. *Explain:* How does Python enforce private attributes?
2. *Do:* Define an abstract `Embedder` with `embed(text)`, and try to instantiate it and an incomplete subclass.

#### The data model `Core`

- [ ] Special methods overview
- [ ] `__len__`, `__getitem__` and sequence behaviour
- [ ] `__eq__` and `__hash__` together
- [ ] `__call__` (used by every neural network module)
- [ ] `__enter__` and `__exit__`
- [ ] Operator overloading
- [ ] Dataclasses
- [ ] Frozen and slotted dataclasses
- [ ] `field(default_factory=...)`
- [ ] `__post_init__` validation
- [ ] Enums
- [ ] `StrEnum`
- [ ] `__slots__` `Advanced`
- [ ] Descriptors `Optional`

**Validate yourself:**

1. *Explain:* What does `@dataclass(frozen=True)` give you over a plain class?
2. *Do:* Implement a `Dataset` class with `__len__` and `__getitem__`, then use `len(ds)`, `ds[0]` and a for loop over it.

### 8. Iterators, generators and context managers

*Datasets rarely fit in memory. Lazy iteration is the mechanism behind data loaders, token streaming and pipelines.*

#### Iterators and generators `Core`

- [ ] Iterable vs iterator
- [ ] `iter()` and `next()`
- [ ] StopIteration
- [ ] Generators
- [ ] yield
- [ ] Generator expressions
- [ ] Lazy evaluation and memory use
- [ ] Generators are single-use
- [ ] `yield from`
- [ ] Chaining generators into pipelines
- [ ] `itertools` essentials (islice, chain, groupby, batched)
- [ ] Sending values into generators `Optional`

**Validate yourself:**

1. *Explain:* What is the memory difference between `[f(x) for x in data]` and `(f(x) for x in data)`?
2. *Do:* Write `batches(iterable, n)` that yields lists of up to n items from any iterable, including a generator.

#### Context managers `Core`

- [ ] Context managers
- [ ] with statement
- [ ] Guaranteed cleanup on exceptions
- [ ] Writing one with `__enter__` and `__exit__`
- [ ] `contextlib.contextmanager`
- [ ] Suppressing exceptions deliberately
- [ ] Multiple managers in one statement
- [ ] `async with` `Important`

**Validate yourself:**

1. *Explain:* Why use `with open(...)` instead of calling close() yourself?
2. *Do:* Write a `timer(label)` context manager that prints elapsed time even when the block raises.

### 9. Errors, files and data formats

*Real data is malformed. Robust parsing with precise failures is most of the work in data pipelines.*

#### Exceptions `Core`

- [ ] Exception handling
- [ ] try, except, else and finally
- [ ] Catching specific exceptions
- [ ] Why bare `except:` is dangerous
- [ ] Raising exceptions
- [ ] Custom exceptions
- [ ] Exception chaining with `raise ... from`
- [ ] EAFP vs LBYL style
- [ ] The exception hierarchy
- [ ] Exception groups and `except*` `Advanced`
- [ ] Cleaning up without swallowing errors

**Validate yourself:**

1. *Explain:* What is the purpose of `else` in a try statement?
2. *Do:* Write `parse_price(text)` that raises a custom `PriceError` chained from the original ValueError.

#### Files and paths `Core`

- [ ] File handling
- [ ] Text vs binary mode
- [ ] Always naming `encoding="utf-8"`
- [ ] Reading line by line
- [ ] Writing safely with a temporary file and replace `Important`
- [ ] `pathlib.Path`
- [ ] Globbing files
- [ ] Temporary files and directories
- [ ] Compressed files `Optional`
- [ ] Newline handling across platforms

**Validate yourself:**

1. *Explain:* Why specify `encoding="utf-8"` explicitly?
2. *Do:* Count lines in every `.log` file below a folder without loading any file fully.

#### JSON, CSV and regular expressions `Core`

- [ ] JSON loading and dumping
- [ ] JSON type mapping and its gaps (dates, tuples, NaN)
- [ ] JSON Lines for datasets
- [ ] Custom JSON encoding `Important`
- [ ] CSV with `DictReader` and `DictWriter`
- [ ] CSV quoting and `newline=""`
- [ ] Regular expressions
- [ ] Groups and named groups
- [ ] Greedy vs lazy matching
- [ ] `re.compile`, `findall`, `finditer` and `sub`
- [ ] Catastrophic backtracking `Important`
- [ ] When not to use a regex
- [ ] YAML and safe loading `Important`
- [ ] Columnar formats such as Parquet (awareness) `Important`

**Validate yourself:**

1. *Explain:* Why is JSON Lines preferred over one large JSON array for datasets?
2. *Do:* Extract the date and level from `2027-01-05 ERROR timeout` with named groups.

### 10. Testing, debugging and logging

*AI systems add uncertainty. The deterministic parts must be tested hard so failures point at the model and not at your plumbing.*

#### Testing with pytest `Core`

- [ ] Unit testing
- [ ] pytest
- [ ] Test discovery rules
- [ ] Plain asserts and rich failure output
- [ ] Fixtures
- [ ] Fixture scopes
- [ ] Parametrised tests
- [ ] Testing exceptions with `pytest.raises`
- [ ] Approximate comparison with `pytest.approx`
- [ ] Mocking
- [ ] Patching where a name is looked up
- [ ] `monkeypatch` and `tmp_path`
- [ ] Markers and selecting tests
- [ ] Coverage and its limits
- [ ] Property-based testing `Advanced`

**Validate yourself:**

1. *Explain:* Your module does `from client import fetch`. Why does patching `client.fetch` have no effect?
2. *Do:* Write one parametrised test covering an empty list, one value and negative values for a `mean` function, with the empty case raising ValueError.

#### Debugging and logging `Core`

- [ ] Reading a traceback from the bottom up
- [ ] Debugging with breakpoints in VS Code
- [ ] `breakpoint()` and pdb commands
- [ ] Post-mortem debugging `Important`
- [ ] Logging
- [ ] Log levels
- [ ] Module-level loggers
- [ ] Handlers and formatters
- [ ] Structured (JSON) logs `Important`
- [ ] `logger.exception` inside except blocks
- [ ] Lazy log formatting
- [ ] Never logging secrets or personal data

**Validate yourself:**

1. *Explain:* Why prefer `logging` over `print` in a service?
2. *Do:* Set a breakpoint inside a loop that triggers only when `i == 50`, and inspect a variable.

### 11. Async and concurrency

*LLM applications spend most of their time waiting on network calls. Async Python is the default serving model.*

#### Async programming `Core`

- [ ] Async programming concepts
- [ ] The event loop
- [ ] Coroutines vs functions
- [ ] `async def` and `await`
- [ ] asyncio
- [ ] `asyncio.run`
- [ ] `asyncio.gather`
- [ ] `asyncio.TaskGroup`
- [ ] Timeouts with `asyncio.timeout`
- [ ] Cancellation
- [ ] Limiting concurrency with a semaphore
- [ ] Async iterators and `async for`
- [ ] Async generators for token streaming
- [ ] Blocking the event loop by mistake
- [ ] Running blocking code with `asyncio.to_thread`

**Validate yourself:**

1. *Explain:* What happens if you call `time.sleep(5)` inside a coroutine?
2. *Do:* Fetch ten simulated 0.2-second calls with a maximum of five at once and measure total time.

#### Threads, processes and the GIL `Important`

- [ ] Concurrency vs parallelism
- [ ] The global interpreter lock
- [ ] Threads for blocking I/O
- [ ] Multiprocessing for CPU-bound Python
- [ ] `concurrent.futures` executors
- [ ] Pickling constraints between processes
- [ ] Start methods and the main guard on Windows
- [ ] Race conditions and locks
- [ ] Queues between workers
- [ ] Why NumPy and PyTorch release the GIL
- [ ] Free-threaded Python (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* You have a pure-Python CPU-heavy function. Will eight threads make it about eight times faster?
2. *Apply:* Choose a model for: 500 HTTP calls, resizing 100,000 images in Python, reading from a blocking database driver inside an async API.

### 12. Performance, memory and packaging

*Knowing where time and memory go separates a notebook experiment from a component you can run in production.*

#### Memory and performance `Important`

- [ ] Memory management
- [ ] Reference counting
- [ ] Garbage collection and reference cycles
- [ ] `sys.getsizeof` and its limits
- [ ] Weak references `Optional`
- [ ] Profiling with cProfile
- [ ] `timeit` for micro-benchmarks
- [ ] Memory profiling with tracemalloc
- [ ] Algorithmic improvements before micro-optimisation
- [ ] Vectorisation preview
- [ ] Caching pure functions
- [ ] Native extensions (awareness) `Optional`

**Validate yourself:**

1. *Explain:* Why does CPython need a cyclic garbage collector when it already has reference counting?
2. *Do:* Profile a script and name the function with the highest cumulative time.

#### Packaging and distribution `Important`

- [ ] Python packaging
- [ ] The src layout
- [ ] Build backends
- [ ] Declaring dependencies and extras
- [ ] Console entry points
- [ ] Wheels vs source distributions
- [ ] Semantic versioning for libraries
- [ ] Editable installs
- [ ] Publishing to a private index `Optional`
- [ ] Pre-commit hooks
- [ ] Continuous integration for a Python project

**Validate yourself:**

1. *Explain:* Why does the src layout catch bugs a flat layout hides?
2. *Do:* Create a package with a console command `wordcount`, install it in editable mode and run it from another folder.

### 13. HTTP clients and APIs in Python

*This is the bridge from your backend experience: consume model APIs and expose your own.*

#### Calling APIs `Core`

- [ ] Making HTTP requests with httpx or requests
- [ ] Query parameters, headers and JSON bodies
- [ ] Timeouts on every call
- [ ] Status handling and raise_for_status
- [ ] Sessions and connection pooling
- [ ] Retries with exponential backoff and jitter
- [ ] Pagination
- [ ] Streaming responses
- [ ] Environment variables for secrets
- [ ] Async clients
- [ ] Testing with a mocked transport

**Validate yourself:**

1. *Explain:* Why is a call without an explicit timeout a production risk?
2. *Do:* Write `get_json(url)` with a 5-second timeout that retries twice on 5xx responses but not on 4xx.

#### Building typed APIs `Core`

- [ ] FastAPI application and routes
- [ ] Path, query and body parameters
- [ ] Pydantic models for request and response
- [ ] Field constraints and validators
- [ ] Automatic OpenAPI documentation
- [ ] Dependency injection with Depends
- [ ] Async vs sync route functions
- [ ] Error responses and exception handlers
- [ ] Testing with TestClient
- [ ] Settings management from the environment
- [ ] ASGI servers and workers

**Validate yourself:**

1. *Explain:* What happens when a FastAPI request body fails validation?
2. *Do:* Build `POST /summaries` accepting text of 1–5000 characters and returning a word count, and test the empty-text case.

## Practical exercises

- Rewrite one small Java or TypeScript utility you know well as idiomatic Python, then delete every line that only exists out of habit
- Build a log parser that streams a file larger than memory with generators
- Write a typed async client that calls ten URLs with a concurrency limit of three and retries failures
- Package a command-line tool with pyproject.toml, install it into a clean environment and run it
- Build Project 01 (Python CLI Expense Analyzer)

## Assessments

- Multiple choice (22 questions): `assessments/mcq/01-python.md`
- Interview questions (11): `assessments/interview/01-python.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/01-python.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/01-python.md`

## Related projects

- Project 01 — Python CLI Expense Analyzer: `projects/01-python-expense-analyzer/README.md`

## Completion criteria

- [ ] All 399 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 75 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 6 of 11 interview questions are rated "confident"

**Milestone achievement:** You can write, type, test, package and serve a Python program without translating from Java or TypeScript in your head.
