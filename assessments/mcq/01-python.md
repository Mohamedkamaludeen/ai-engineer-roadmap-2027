# Multiple choice — Module 01: Python Programming for AI Engineering

22 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/01-python.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Python fundamentals*

What does CPython do with your source file before executing it?

- **A.** Converts it to JVM bytecode
- **B.** Executes each source line as text and compiles only the functions that are called more than once
- **C.** Compiles it ahead of time to native machine code
- **D.** Compiles it to bytecode, which the interpreter loop then runs

## Question 2

*Intermediate · Python fundamentals*

A package installs without errors, but a notebook still reports ModuleNotFoundError. Which check finds the cause fastest?

- **A.** Restart the computer so PATH is refreshed
- **B.** Reinstall the package with the upgrade flag
- **C.** Delete every __pycache__ folder, because old bytecode can point to a removed package version
- **D.** Compare sys.executable in the notebook with the interpreter used for the install

## Question 3

*Beginner · Variables and data types*

What does this program print?
```py
a = [1, 2]
b = a
b += [3]
print(a, a is b)
```

- **A.** [1, 2] False
- **B.** [1, 2] True
- **C.** [1, 2, 3] True
- **D.** [1, 2, 3] False

## Question 4

*Intermediate · Variables and data types*

Which expressions evaluate to True? (Select all that apply)

- **A.** isinstance(True, int)
- **B.** float("nan") == float("nan")
- **C.** -7 // 2 == -4
- **D.** 0.1 + 0.2 == 0.3

## Question 5

*Beginner · Strings*

You need to remove the suffix ".json" from many file names. Which call is correct for every name?

- **A.** name[:-5]
- **B.** name.replace(".json", "")
- **C.** name.strip(".json")
- **D.** name.removesuffix(".json")

## Question 6

*Intermediate · Collections*

Which statement creates a 3×3 grid whose rows can be modified independently?

- **A.** grid = [[0] * 3] * 3
- **B.** grid = [[0] * 3 for _ in range(3)]
- **C.** row = [0] * 3; grid = [row, row, row]
- **D.** grid = list([[0] * 3] * 3)

## Question 7

*Intermediate · Collections*

You deduplicate document ids with list(set(ids)) and the order differs between runs. What is the best fix if first-seen order matters?

- **A.** sorted(set(ids))
- **B.** list(dict.fromkeys(ids))
- **C.** list(frozenset(ids))
- **D.** list(set(sorted(ids)))

## Question 8

*Intermediate · Collections*

Which object can be used as a dictionary key?

- **A.** ["eu-west-1", 443]
- **B.** ("eu-west-1", [443])
- **C.** ("eu-west-1", 443)
- **D.** {"region": "eu-west-1"}

## Question 9

*Beginner · Control flow*

What does the else block of a for loop do?

- **A.** It runs after every iteration whose if condition failed
- **B.** It runs when the loop ends without executing break
- **C.** It runs only if an exception was raised in the loop
- **D.** It runs only when the iterable is empty

## Question 10

*Intermediate · Functions*

What does this program print?
```py
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

add("a")
print(add("b"))
```

- **A.** TypeError
- **B.** ['a', 'b']
- **C.** ['b']
- **D.** [['a'], 'b']

## Question 11

*Advanced · Functions*

Why should a decorator apply functools.wraps to its inner wrapper function?

- **A.** To make the decorated function run faster by caching its attributes between calls
- **B.** To catch exceptions raised by the original function
- **C.** To let the decorator accept arguments
- **D.** To keep the original name, docstring and signature metadata visible to tools

## Question 12

*Intermediate · Functions*

A parameter is annotated count: int and a caller passes "5". What happens in plain Python?

- **A.** The call proceeds with the string; only a static checker or validation library objects
- **B.** The module fails to import
- **C.** Python raises TypeError at call time
- **D.** Python converts the string to the annotated type, if a conversion is possible without loss of information

## Question 13

*Intermediate · Object-oriented Python*

Two instances of this class are created and one calls add("x"). What does the other instance's tags contain?
```py
class Doc:
    tags = []
    def add(self, t):
        self.tags.append(t)
```

- **A.** None
- **B.** ['x']
- **C.** []
- **D.** Accessing it raises AttributeError

## Question 14

*Advanced · Object-oriented Python*

Why does calling model(x) work on a PyTorch module even though model is an object and not a function?

- **A.** Its class defines __call__, which runs hooks and then forward
- **B.** The instance is converted to a lambda when imported
- **C.** Objects with a method named forward are callable by default
- **D.** PyTorch patches the interpreter to allow calls on tensors

## Question 15

*Intermediate · Iterators, generators and context managers*

You write gen = (clean(l) for l in lines), then call sum(1 for _ in gen) and afterwards loop over gen. What does the loop see?

- **A.** A RuntimeError about reuse
- **B.** Nothing, because the generator was exhausted by the count
- **C.** All cleaned lines again
- **D.** Only the last line

## Question 16

*Advanced · Errors, files and data formats*

Which option best explains why `except Exception: pass` around a record parser is harmful in a data pipeline?

- **A.** It makes the loop run significantly slower
- **B.** It stops finally blocks from running
- **C.** It hides schema changes and programming errors, silently shrinking the dataset
- **D.** It catches KeyboardInterrupt and blocks Ctrl+C

## Question 17

*Intermediate · Testing, debugging and logging*

billing.py contains "from gateway import charge". Which target must a test patch so that billing uses the fake?

- **A.** gateway.charge
- **B.** charge, in the test module
- **C.** billing.charge
- **D.** builtins.charge

## Question 18

*Advanced · Async and concurrency*

An async API handler calls a blocking SDK that takes 3 seconds. What is the effect on other requests served by the same event loop, and the simplest fix?

- **A.** They stall; add await before the blocking call
- **B.** They are unaffected, because async def functions run in parallel threads
- **C.** They all stall until it returns; wrap the call in asyncio.to_thread
- **D.** They stall; mark the SDK function with the async keyword

## Question 19

*Intermediate · Async and concurrency*

Which workloads benefit from a process pool rather than asyncio on a standard GIL build? (Select all that apply)

- **A.** Streaming tokens from a model API to a browser
- **B.** Running a pure-Python simulation with many independent seeds
- **C.** Parsing 200,000 documents with CPU-heavy pure-Python code
- **D.** Waiting on 1,000 slow HTTP responses

## Question 20

*Advanced · Performance, memory and packaging*

What is the main benefit of the src layout for a Python package?

- **A.** Tests import the installed package, so missing files in the build are detected
- **B.** Imports run faster because the path is shorter
- **C.** It removes the need for a pyproject.toml file
- **D.** It is the only layout that build tools support

## Question 21

*Beginner · HTTP clients and APIs in Python*

A FastAPI endpoint declares a Pydantic body with text: str = Field(min_length=1). A client sends {"text": ""}. What happens?

- **A.** Your function runs with text set to None
- **B.** FastAPI responds 500 because of an unhandled error
- **C.** The response is 200 with an empty result, because the constraint is only documentation
- **D.** FastAPI responds 422 with details and your function never runs

## Question 22

*Advanced · HTTP clients and APIs in Python*

Which retry policy is appropriate for calls to a rate-limited model API?

- **A.** Retry 429 and 5xx with exponential backoff, jitter and a maximum attempt count
- **B.** Retry only 4xx responses because they indicate client problems
- **C.** Never retry, because POST requests are not idempotent
- **D.** Retry every non-200 status immediately up to ten times
