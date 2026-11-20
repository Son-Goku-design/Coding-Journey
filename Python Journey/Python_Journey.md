# Python Journey: From Absolute Beginner to Advanced

Welcome to your **Python Journey**! This roadmap is designed for someone with **zero prior coding experience** and takes you step-by-step all the way to writing clean, Pythonic, real-world software.

Our focus is **how the logic works**—understanding *why* Python executes each line the way it does, how data flows through your program, and how to break problems down before writing a single line of code.

---

## How This Curriculum Works

1. **Modules (`Module_XX_<Category_Name>.md`):** Each module is a dedicated study guide with plain-English analogies, line-by-line execution traces, progressive examples, common beginner mistakes, and 8 practice exercises (3 Easy, 3 Medium, 2 Logic Challenges).
2. **Milestone Projects:** After key blocks of modules, we pause to build a complete, practical project together—step by step—before moving on.

---

## Curriculum Overview

| Stage | Module / Milestone | Focus |
| :--- | :--- | :--- |
| **Foundations** | Module 01: Foundations | How Python thinks, variables, data types, I/O, operators |
| **Logic & Flow** | Module 02: Control Flow | Decisions (`if/elif/else`) and repetition (`while`, `for`) |
| **Modularity** | Module 03: Functions | Reusable logic, parameters, return values, scope |
| **Checkpoint 1** | **Milestone Project 1** | **Interactive Menu-Driven CLI Contact Book** |
| **Data** | Module 04: Core Data Structures & Strings | Lists, tuples, dicts, sets, strings, comprehensions |
| **Persistence** | Module 05: File Handling & Persistence | Reading/writing `.txt`, `.csv`, and `.json` files |
| **Checkpoint 2** | **Milestone Project 2** | **Persistent Menu-Driven Expense Tracker or To-Do Manager** |
| **Reliability** | Module 06: Error Handling, Debugging & Modules | Exceptions, tracebacks, debugging, imports, `venv` |
| **Architecture** | Module 07: Object-Oriented Programming (OOP) | Classes, objects, encapsulation, inheritance, dunder methods |
| **Checkpoint 3** | **Milestone Project 3** | **Bank Account or Library Management System** |
| **Mastery** | Module 08: Pythonic & Advanced Concepts | Iterators, generators, decorators, context managers, type hints |
| **Real World** | Module 09: APIs, Data, Automation & Testing | REST APIs, `requests`, `argparse` CLIs, `pytest`, logging |
| **Checkpoint 4** | **Milestone Project 4** | **Real-World CLI Data/API Automation Tool** |
| **Horizons** | Module 10: Concurrency & Next Steps | `threading`, `multiprocessing`, `asyncio`, specialization paths |

---

## Detailed Roadmap

---

### Module 01: Foundations — How Python Thinks, Variables, Data Types & Operators
**Goal:** Understand how a computer reads instructions line by line, how data is stored in memory, and how to perform basic calculations and interactions.

**Topics & Sub-contents:**
1. **How Python Runs Code & Your First Program**
   - What a program is (step-by-step instructions)
   - Running Python scripts vs. interactive mode (REPL)
   - Using `print()` to display output
   - Writing comments (`#`) to explain *why* code exists
2. **Variables & Memory Labels**
   - What a variable really is (a name tag attached to a value in memory, not a rigid box)
   - Assignment (`=`) vs. equality (`==`)
   - Variable naming rules and `snake_case` conventions
   - Reassigning variables and tracing state changes
3. **Core Primitive Data Types**
   - Integers (`int`) — whole numbers
   - Floating-point numbers (`float`) — decimals
   - Strings (`str`) — text in quotes
   - Booleans (`bool`) — `True` and `False`
   - `None` — representing the intentional absence of a value
4. **Type Inspection & Type Conversion (Casting)**
   - Checking types with `type()`
   - Converting between types: `int()`, `float()`, `str()`, `bool()`
   - Why `"5" + "3"` is `"53"` while `5 + 3` is `8`
5. **User Input & Output Formatting**
   - Getting text from the user with `input()` (and why `input()` *always* returns a string)
   - Formatting output cleanly with **f-strings** (`f"Hello, {name}"`)
6. **Operators & Order of Operations**
   - Arithmetic operators: `+`, `-`, `*`, `/` (true division), `//` (floor division), `%` (modulo/remainder), `**` (exponent)
   - Shorthand assignment operators: `+=`, `-=`, `*=`, `/=`
   - Comparison operators: `==`, `!=`, `>`, `<`, `>=`, `<=`
   - Logical operators: `and`, `or`, `not`
   - Operator precedence (PEMDAS/BODMAS in Python)

**By the end of Module 01, you will understand:**
How Python executes code top-to-bottom, how values and variables live in memory, how to take user input, convert data types safely, and evaluate mathematical and logical expressions.

---

### Module 02: Control Flow — Making Decisions & Repeating Actions
**Goal:** Move beyond straight-line scripts by teaching your program how to branch based on conditions and repeat tasks automatically.

**Topics & Sub-contents:**
1. **Boolean Logic & Truthiness**
   - How expressions evaluate to `True` or `False`
   - Truthy and Falsy values in Python (`0`, `""`, `None`, empty collections vs. non-empty values)
   - Short-circuit evaluation with `and` and `or`
2. **Conditional Statements (`if`, `elif`, `else`)**
   - How Python uses indentation (whitespace) to define code blocks
   - Single branch (`if`), two branches (`if` / `else`), multi-branch (`if` / `elif` / `else`)
   - Why order of `elif` conditions matters
   - Nested conditionals (and when to flatten them for readability)
3. **`while` Loops (Condition-Controlled Repetition)**
   - How a `while` loop checks its condition before every iteration
   - Updating loop variables to avoid infinite loops
   - Sentinel-controlled loops (e.g., "type `quit` to exit")
4. **`for` Loops & `range()` (Count-Controlled & Sequence Repetition)**
   - Iterating over sequences (characters in a string, numbers in `range()`)
   - Understanding `range(stop)`, `range(start, stop)`, and `range(start, stop, step)`
   - Tracing loop variables iteration by iteration
5. **Loop Control & Nested Loops**
   - `break` (exit the loop immediately) and `continue` (skip to the next iteration)
   - The `else` clause on loops (when a loop finishes without hitting `break`)
   - Nested loops (a loop inside a loop) and how inner/outer counters move

**By the end of Module 02, you will understand:**
How to trace branching logic and loops on paper, how to choose between `for` and `while`, and how to build interactive programs that keep running until the user decides to stop.

---

### Module 03: Functions — Reusable Logic & Scope
**Goal:** Stop repeating yourself by packaging logic into named, reusable building blocks with clear inputs and outputs.

**Topics & Sub-contents:**
1. **Why Functions Exist & Defining Functions**
   - Breaking big problems into small, testable pieces
   - `def` keyword, function names, and calling a function
   - Execution flow: what happens when Python "jumps" into a function and returns
2. **Parameters vs. Arguments**
   - Positional arguments
   - Keyword arguments (improving readability)
   - Default parameter values (and the rule that defaults come last)
3. **`return` vs. `print()`**
   - Why `print()` only shows text on screen while `return` hands data back to the caller
   - Returning `None` implicitly vs. explicitly
   - Early returns to keep logic clean
   - Returning multiple values (tuple unpacking preview)
4. **Variable Scope (Where Variables Live)**
   - Local scope vs. Global scope
   - Why modifying global variables inside functions is usually a bad idea
   - The **LEGB** rule (Local, Enclosing, Global, Built-in)
5. **Writing Clean Functions**
   - Single Responsibility Principle (one function = one clear job)
   - Writing docstrings (`"""..."""`) to document purpose, inputs, and outputs
6. **Flexible Arguments & Quick Functions**
   - Introduction to `*args` (variable positional arguments) and `**kwargs` (variable keyword arguments)
   - Brief introduction to `lambda` (anonymous one-line functions)

**By the end of Module 03, you will understand:**
How to design modular programs made of small, focused functions, how data enters and leaves functions, and how Python resolves variable names across scopes.

---

### >>> MILESTONE PROJECT 1: Interactive Menu-Driven CLI Contact Book
*(Unlocked after Modules 01–03: Data Types, Operators, Conditionals, Loops, and Functions)*

- **Goal:** Build a text-based Contact Book application that runs in a continuous menu loop until the user chooses to exit.
- **Core Features:** Add a contact, View all contacts, Search for a contact, Update a contact, Delete a contact, Exit.
- **Logic Focus:** Designing a clean main loop (`while`), dispatching user choices (`if/elif/else`), validating input, and organizing each action into its own well-named function.

---

### Module 04: Core Data Structures & String Mastery
**Goal:** Learn how Python organizes collections of data in memory and how to choose the right structure for each problem.

**Topics & Sub-contents:**
1. **Strings in Depth**
   - Indexing (positive and negative) and slicing (`[start:stop:step]`)
   - String immutability (why you create new strings instead of editing in place)
   - Essential string methods: `.strip()`, `.lower()`, `.upper()`, `.split()`, `.join()`, `.replace()`, `.find()`, `.startswith()`, `.endswith()`
2. **Lists (Ordered, Mutable Collections)**
   - Creating lists, indexing, and slicing
   - Mutability: modifying elements in place
   - Adding & removing: `.append()`, `.insert()`, `.extend()`, `.pop()`, `.remove()`, `del`
   - Searching & sorting: `in`, `.index()`, `.count()`, `.sort()` vs. `sorted()`, `.reverse()`
   - Shallow copy pitfall (`b = a` vs. `b = a.copy()`)
   - Nested lists (2D grids/tables)
3. **Tuples (Ordered, Immutable Collections)**
   - Creating tuples (including the single-element trailing comma `(42,)`)
   - Packing and unpacking tuples (`x, y = point`)
   - When to use a tuple instead of a list (fixed records, safety, dictionary keys)
4. **Dictionaries (Key–Value Mappings)**
   - How hash-based lookup works conceptually (instant lookup by key)
   - Creating, accessing (`d[key]` vs. `d.get(key)`), adding, updating, and deleting keys
   - Iterating over `.keys()`, `.values()`, and `.items()`
   - Nested dictionaries (representing structured records like users or products)
5. **Sets (Unordered Collections of Unique Items)**
   - Creating sets (and why `{}` is an empty dict, not an empty set)
   - Automatic deduplication and fast membership testing (`in`)
   - Set math: union (`|`), intersection (`&`), difference (`-`), symmetric difference (`^`)
6. **Comprehensions (Pythonic Data Transformation)**
   - List comprehensions (with and without `if` filtering)
   - Dictionary comprehensions and Set comprehensions
   - Knowing when a comprehension is cleaner vs. when a regular `for` loop is clearer

**By the end of Module 04, you will understand:**
The strengths, trade-offs, and mutability rules of Python's four core collections (`list`, `tuple`, `dict`, `set`), how to slice and manipulate text, and how to transform collections concisely.

---

### Module 05: File Handling & Persistence (Text, CSV, JSON)
**Goal:** Make your programs remember data even after they finish running by reading from and writing to files on disk.

**Topics & Sub-contents:**
1. **Files & Paths Basics**
   - Relative vs. absolute file paths
   - Using `pathlib.Path` for clean, cross-platform paths
2. **Reading & Writing Text Files**
   - Opening files with `open()` and modes (`"r"`, `"w"`, `"a"`, `"x"`)
   - Why the `with` statement (context manager) is essential for safely closing files
   - Reading methods: `.read()`, `.readline()`, `.readlines()`, and iterating line by line
   - Writing methods: `.write()`, `.writelines()`, and managing newlines (`\n`)
3. **Working with CSV Files**
   - What CSV (Comma-Separated Values) is and where it is used
   - Reading and writing rows with `csv.reader` / `csv.writer`
   - Working with headers cleanly using `csv.DictReader` / `csv.DictWriter`
4. **Working with JSON Files**
   - What JSON is and how it maps to Python dicts, lists, strings, numbers, booleans, and `None`
   - Saving Python data to a file with `json.dump()` (including `indent=4`)
   - Loading data back into Python with `json.load()`
   - String conversion with `json.dumps()` and `json.loads()`
5. **Persistence Pattern in Applications**
   - Load-on-startup, modify-in-memory, save-on-change (or save-on-exit)
   - Handling the "first run" case when the data file doesn't exist yet

**By the end of Module 05, you will understand:**
How programs persist state to disk, how to safely open and close files, and how to serialize/deserialize structured Python data using CSV and JSON.

---

### >>> MILESTONE PROJECT 2: Persistent Menu-Driven Expense Tracker or To-Do Manager
*(Unlocked after Modules 04–05: Lists, Tuples, Dictionaries, Sets, Strings, and File I/O)*

- **Goal:** Build an Expense Tracker (or To-Do Manager) that stores records in a JSON (or CSV) file so data survives across program restarts.
- **Core Features:** Add item, View/Filter items (by category, date, or status), Summary/Totals calculation, Edit/Delete item, Automatic Save & Load.
- **Logic Focus:** Modeling records as lists of dictionaries, transforming/filtering data, and keeping in-memory state synchronized with disk storage.

---

### Module 06: Error Handling, Debugging & Modules
**Goal:** Write resilient programs that don't crash on unexpected input, learn how to diagnose bugs systematically, and organize code across multiple files.

**Topics & Sub-contents:**
1. **Understanding Errors & Tracebacks**
   - Syntax errors vs. Runtime exceptions
   - How to read a Python traceback from bottom to top
   - Common built-in exceptions: `ValueError`, `TypeError`, `KeyError`, `IndexError`, `FileNotFoundError`, `ZeroDivisionError`
2. **Handling Exceptions Gracefully**
   - `try` and `except` blocks (catching specific exceptions, never bare `except:`)
   - Using `else` (runs only if no exception occurred) and `finally` (always runs for cleanup)
   - Raising exceptions intentionally with `raise`
   - Creating simple custom exception classes (preview for OOP)
3. **Debugging Strategies**
   - Forming a hypothesis before changing code
   - Strategic `print()` / f-string debugging (`f"{var=}"`)
   - Stepping through code with breakpoints in an IDE or `pdb`
4. **Modules & Packages**
   - Splitting a growing program into multiple `.py` files
   - `import module`, `from module import name`, and aliases (`as`)
   - Understanding `if __name__ == "__main__":`
   - Organizing packages with folders and `__init__.py`
5. **Virtual Environments & External Packages**
   - Why isolated environments matter (`python -m venv .venv`)
   - Installing packages with `pip` and tracking them in `requirements.txt`
6. **Essential Standard Library Modules**
   - `datetime` (dates, times, formatting)
   - `random` (choices, shuffling, numbers)
   - `math` and `statistics`
   - `os` and `pathlib`

**By the end of Module 06, you will understand:**
How to prevent crashes with targeted exception handling, how to read tracebacks and debug methodically, and how to structure multi-file Python projects with isolated environments.

---

### Module 07: Object-Oriented Programming (OOP) & Clean Architecture
**Goal:** Model real-world entities and complex systems cleanly by bundling data (state) and behavior (methods) together into classes.

**Topics & Sub-contents:**
1. **Thinking in Objects**
   - Procedural programming vs. Object-Oriented Programming
   - Class (blueprint) vs. Object / Instance (the actual thing built from the blueprint)
2. **Classes, Attributes & Methods**
   - Defining a class (`class`)
   - The constructor `__init__` and what `self` actually represents
   - Instance attributes vs. Class attributes
   - Instance methods, `@classmethod`, and `@staticmethod`
3. **Encapsulation & Data Protection**
   - Keeping an object's internal state valid
   - Naming conventions: `_protected` and `__private` (name mangling)
   - Using `@property` and `@<name>.setter` for controlled attribute access
4. **Inheritance & Polymorphism**
   - Sharing behavior with parent/child classes (`class Dog(Animal):`)
   - Using `super()` to extend parent behavior
   - Method overriding and polymorphism (different objects responding to the same method call)
5. **Special (Dunder) Methods**
   - Making your objects feel like built-in Python types
   - `__str__` (user-friendly display) vs. `__repr__` (developer debugging)
   - `__eq__`, `__lt__`, `__len__`, `__getitem__`
6. **Clean OOP Design**
   - **Composition over Inheritance** ("has-a" vs. "is-a" relationships)
   - Separating business logic (models/services) from user interface (CLI input/print)

**By the end of Module 07, you will understand:**
How classes and objects work under the hood, how `self` binds data to methods, and how to architect multi-class applications cleanly without tangling UI code with business logic.

---

### >>> MILESTONE PROJECT 3: Bank Account or Library Management System
*(Unlocked after Modules 06–07: Error Handling, Modules, and OOP)*

- **Goal:** Architect a Bank Account System (accounts, deposits, withdrawals, transfers, transaction history) or Library Management System (books, members, borrowing, returning, due dates) using OOP.
- **Core Features:** Multiple interacting classes, custom exceptions (e.g., `InsufficientFundsError` or `BookUnavailableError`), persistent storage (optional JSON save/load), and a clean separation between model classes and the CLI menu.
- **Logic Focus:** Designing class responsibilities, enforcing invariants inside methods, handling edge cases with exceptions, and organizing code across modules.

---

### Module 08: Pythonic & Advanced Core Concepts
**Goal:** Unlock Python's expressive power—write memory-efficient, reusable, idiomatic Python used in production codebases.

**Topics & Sub-contents:**
1. **First-Class Functions & Closures**
   - Treating functions as values (passing functions into functions, returning functions)
   - Inner functions and closures (functions that "remember" their enclosing scope)
2. **Iterators & the Iteration Protocol**
   - Iterable vs. Iterator (`__iter__` and `__next__`)
   - How a `for` loop actually works under the hood (`iter()`, `next()`, `StopIteration`)
3. **Generators & Lazy Evaluation**
   - Writing generator functions with `yield`
   - Why generators save memory on large datasets
   - Generator expressions (`(x * 2 for x in range(10))`)
4. **Decorators**
   - How decorators wrap and enhance functions without modifying their source code
   - The `@decorator` syntax
   - Preserving function metadata with `functools.wraps`
   - Practical decorators (timing, logging, retry, access checks)
   - Decorators that accept arguments
5. **Context Managers**
   - How the `with` statement guarantees setup and cleanup
   - Writing custom context managers with `__enter__` and `__exit__`
   - Writing concise context managers with `@contextlib.contextmanager`
6. **Pythonic Functional Helpers**
   - `enumerate()`, `zip()`, `any()`, `all()`
   - `sorted()` with custom `key=` functions
   - `map()` and `filter()` (and when comprehensions are preferred)
   - `collections` highlights (`Counter`, `defaultdict`, `namedtuple`)
7. **Type Hinting & `dataclasses`**
   - Annotating variables and functions (`name: str`, `-> list[int]`, `Optional`, union `|`)
   - Reducing boilerplate in data-holding classes with `@dataclass`

**By the end of Module 08, you will understand:**
What makes code truly "Pythonic," how iteration and `with` blocks work internally, how to build decorators and memory-efficient generators, and how to make code self-documenting with type hints and dataclasses.

---

### Module 09: Working with APIs, Data, Automation & Testing
**Goal:** Connect Python to the outside world, automate real workflows, build professional CLI tools, and prove your code works with automated tests.

**Topics & Sub-contents:**
1. **How the Web & REST APIs Work**
   - Clients, servers, URLs, endpoints, and HTTP methods (`GET`, `POST`, `PUT`, `DELETE`)
   - HTTP status codes (`200`, `201`, `400`, `401`, `404`, `500`)
   - Headers, query parameters, and JSON payloads
2. **Consuming APIs in Python**
   - Making HTTP requests with the `requests` library
   - Checking `response.status_code` and `response.raise_for_status()`
   - Parsing JSON responses and handling network/timeout errors
   - Managing API keys safely with environment variables (`.env` / `os.environ`)
3. **Building Professional CLI Tools**
   - Parsing command-line arguments, flags, and subcommands with `argparse`
   - Exit codes and user-friendly terminal output
4. **Automated Testing with `pytest`**
   - Why manual testing doesn't scale
   - Writing unit tests and assertions (`assert`)
   - Testing edge cases and expected exceptions (`pytest.raises`)
   - Fixtures for reusable test setup
   - Mocking external API calls (`unittest.mock`) so tests run fast and offline
5. **Production Habits & Code Quality**
   - Using the `logging` module instead of `print()` for diagnostics
   - Following PEP 8 style guidelines and formatting/linting tools
   - Structuring a real Python repository (`src/`, `tests/`, `README.md`, `requirements.txt`)

**By the end of Module 09, you will understand:**
How to fetch and process live data from web APIs, build configurable command-line tools, protect secrets, and write automated tests that verify your logic.

---

### >>> MILESTONE PROJECT 4: Real-World CLI Data/API Automation Tool
*(Unlocked after Modules 08–09: Iterators, Generators, Decorators, Context Managers, and APIs)*

- **Goal:** Build a real-world CLI tool that fetches live data from a public API (e.g., weather, currency rates, GitHub repos, or news/stocks), processes or filters it, caches/saves results, and exports a clean report.
- **Core Features:** `argparse` CLI interface, API client module with error handling & retries (e.g., via a decorator), generator-based data processing pipeline, JSON/CSV export, logging, and a `pytest` test suite with mocked API responses.
- **Logic Focus:** Integrating advanced Python features naturally into a reliable, testable, real-world automation tool.

---

### Module 10 (Bonus): Concurrency & Modern Python Horizons
**Goal:** Understand how Python handles doing multiple things at once and chart your path after completing the core curriculum.

**Topics & Sub-contents:**
1. **Concurrency vs. Parallelism**
   - I/O-bound tasks (waiting on network/disk) vs. CPU-bound tasks (heavy math)
   - What the GIL (Global Interpreter Lock) means in practice
2. **Threads, Processes & Asyncio**
   - `threading` (for I/O-bound concurrency)
   - `multiprocessing` (for CPU-bound parallelism)
   - `asyncio` (`async` / `await`, event loop) for high-concurrency network tasks
3. **Where to Go Next**
   - Web Backends (FastAPI, Django, Flask)
   - Data & AI (NumPy, Pandas, Polars, scikit-learn)
   - Automation & DevOps (scripting, scraping, cloud SDKs)

---

*Roadmap ready! Tell me which Module you want to start with (for example, **Module 01: Foundations**), and I will generate its full study guide.*
