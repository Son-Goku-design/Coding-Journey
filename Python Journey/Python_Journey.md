# Python Journey: From Absolute Beginner to AI/ML Engineer & Data Scientist

Welcome to your **Python to AI/ML Engineer & Data Scientist Roadmap** — updated for the **current (2026+) and future job market**! This curriculum starts from **zero prior coding experience** and takes you step-by-step from core Python logic to **SQL & modern analytical engines (`Polars` + `DuckDB`), statistical experimentation (A/B testing), classical & explainable ML, Deep Learning & fine-tuning (`PyTorch` + `LoRA` + `ONNX`), Agentic AI (`RAG` + `MCP`), systematic Evals, and production MLOps**.

Our focus stays consistent at every stage: **understand *how* and *why* the logic works**—and move cleanly beyond toy notebooks into **reproducible, tested, production-ready systems**.

> **Python + Java Synergy:** This Python track is your **primary career engine (~75–80% focus)** for Data Science, ML/DL, and Applied AI. See the root [`README.md`](../README.md) for how it pairs with [`Java Journey`](../Java%20Journey/00_Java_Journey_Roadmap.md) for enterprise JVM backends, streaming (Kafka/Spark), ONNX inference, and university coursework.

---

## How This Curriculum Works

1. **Modules (`Module_XX_<Name>.md`):** Concise, practical study guides with plain-English analogies, execution traces, clean code examples, AI/ML & DS connections, common mistakes, and difficulty-graded assignments (**Easy**, **Medium**, **Logic Challenges**, **AI/ML Bonus**).
2. **Milestone Projects (5 Checkpoints):** After each major stage, you build a complete, portfolio-worthy, Git-versioned project before leveling up.
3. **Modern Environment Tooling (`uv`):** Use [`uv_Setup_and_Starter_Guide.md`](./uv_Setup_and_Starter_Guide.md) to manage Python versions, scripts, linters (`ruff`), and lockfile-reproducible projects cleanly from day one.
4. **3 Career Specializations Covered (Shared Core + Role Capstone):**
   - **Data Scientist:** SQL + DuckDB, Probability/Statistics, A/B Testing & Causal Thinking, EDA, Tabular ML + SHAP Explainability, Business Storytelling & Baseline APIs.
   - **Machine Learning Engineer (MLE):** SWE rigor (Git/CI/Testing/Typing), PyTorch, Fine-Tuning (`LoRA`/Quantization), Inference Optimization (`vLLM`/`ONNX`), Feature Pipelines & MLOps.
   - **Applied AI / Agent Engineer:** Async LLM APIs, Pydantic Structured Outputs, Hybrid RAG, Tool-Calling & **MCP (Model Context Protocol)**, Stateful Agents, Offline/Online Evals & Tracing.

---

## Curriculum Overview

| Stage | Module / Milestone | Focus | Status |
| :--- | :--- | :--- | :---: |
| **Stage 1: Core Python** | [**Module 01: Foundations**](./Module%201%20-%20Foundations/Module_01_Foundations.md) | How Python thinks, variables, primitive types, float precision, I/O, operators | Ready |
| **Stage 1: Core Python** | [**Module 02: Control Flow**](./Module%202%20-%20Control%20Flow/Module_02_Control_Flow.md) | Decisions (`if/elif/else`), thresholds, `while`/`for` loops, nested & early-stopping loops | Ready |
| **Stage 1: Core Python** | [**Module 03: Functions**](./Module%203%20-%20Functions/Module_03_Functions.md) | Reusable logic, parameters, `return`, LEGB scope, type hints preview, `*args`/`**kwargs`, `lambda`, recursion | Ready |
| **Checkpoint 1** | **Milestone Project 1** | **Interactive Menu-Driven CLI Contact Book / Dataset Metric Calculator** | Project |
| **Stage 1: Core Python** | [**Module 04: Core Data Structures & Complexity Basics**](./Module%204%20-%20Core%20Data%20Structures/Module_04_Core_Data_Structures.md) | Strings & text prep, lists & 2D matrices, shallow vs. `deepcopy`, tuples, dicts, sets, **LIFO/FIFO (`deque`)**, **Big-O intuition**, comprehensions | Ready |
| **Stage 2: Software & Data Eng** | **Module 05: File I/O, Data Formats, `uv`, Git & CLI** | `pathlib`, CSV/JSON/**JSONL**/**Parquet**, `uv` projects, `.env` secrets, **Git workflows & Linux/Shell basics** | Upcoming |
| **Checkpoint 2** | **Milestone Project 2** | **Persistent Dataset Cleaner & JSONL/CSV Explorer (`uv` + Git)** | Project |
| **Stage 2: Software & Data Eng** | **Module 06: Errors, Debugging, Packages, Testing & Code Quality** | Tracebacks, `try/except`, `logging`, packages, `pytest`, **reproducibility/seeds**, **`ruff` & static typing (`mypy`/`pyright`)** | Upcoming |
| **Stage 2: Software & Data Eng** | **Module 07: OOP for ML Systems** | Classes, encapsulation, inheritance vs. composition, **`__len__`/`__getitem__`/`__call__`** (PyTorch pattern), `@dataclass`, `Protocol`/`ABC` | Upcoming |
| **Checkpoint 3** | **Milestone Project 3** | **Pure-Python Mini ML Pipeline Framework (OOP + `pytest` + `ruff`)** | Project |
| **Stage 2: Software & Data Eng** | **Module 08: Pythonic, Streaming & Async Python** | Iterators, **generators (`yield`)** for large datasets, decorators, context managers, **Pydantic v2**, **`asyncio` + `httpx`** & `multiprocessing` | Upcoming |
| **Stage 3: Data Science & Classical ML** | **Module 09: Math in Code & Modern Scientific Python (`NumPy`, `Pandas`, `Polars`, EDA)** | Linear algebra & calculus intuition in `NumPy`, `Pandas` & **Arrow-backed `Polars`** lazy DataFrames, EDA (`Matplotlib`/`Seaborn`/`Plotly`), Notebooks (`Jupyter`/`Marimo`) -> `.py` scripts | Upcoming |
| **Stage 3: Data Science & Classical ML** | **Module 10: SQL (`PostgreSQL` & `DuckDB`), Statistics & Experimentation (A/B Testing)** | **SQL** (CTEs, Window Functions, Joins, Tuning), local SQL on Parquet/JSONL via **`DuckDB`**, Probability, Hypothesis Testing, Confidence Intervals, **A/B Testing & Causal Intuition** | Upcoming |
| **Stage 3: Data Science & Classical ML** | **Module 11: Classical ML, Time Series & Explainability (`scikit-learn`, `XGBoost`, `SHAP`)** | Leak-free `Pipeline`/`ColumnTransformer`, Supervised/Unsupervised, **Gradient Boosted Trees (`XGBoost`/`LightGBM`)**, **Time-Series temporal splits**, Metrics, `Optuna`, **SHAP & Fairness** | Upcoming |
| **Checkpoint 4** | **Milestone Project 4** | **End-to-End Tabular ML & Analytics System (SQL/DuckDB + Polars + GBDT + SHAP)** | Project |
| **Stage 4: Deep Learning, Applied AI & MLOps** | **Module 12: Deep Learning, PyTorch Engineering & Fine-Tuning** | Tensors, CUDA/MPS, autograd/backprop, `nn.Module`, `DataLoader`, Transformers & Multimodal intuition, Hugging Face, **PEFT/LoRA & Quantization**, **ONNX Export** (Java bridge!) | Upcoming |
| **Stage 4: Deep Learning, Applied AI & MLOps** | **Module 13: Applied AI — LLMs, Hybrid RAG, Agents & MCP** | Async LLM APIs, Pydantic structured outputs, Embeddings & Hybrid Vector Search (`pgvector`/Qdrant), Reranking, **Model Context Protocol (MCP)**, **Stateful/Graph Agents**, Context Engineering & Guardrails | Upcoming |
| **Stage 4: Deep Learning, Applied AI & MLOps** | **Module 14: Evals, Observability, MLOps & Production Deployment** | Golden JSONL **Evals** (code + LLM-as-a-Judge), **Tracing (`Langfuse`/`MLflow`/OTel)**, **`FastAPI`**, **`vLLM`/`ONNX`**, **Docker**, **CI/CD (GitHub Actions)**, Drift Monitoring & **EU AI Act Governance** | Upcoming |
| **Checkpoint 5** | **Milestone Project 5 (Capstone)** | **Production AI / ML / Data Science Capstone (3 Career Tracks)** | Capstone |

---

## Detailed Roadmap

---

### Stage 1: Core Python Foundations

---

### Module 01: Foundations — How Python Thinks, Variables, Data Types & Operators
*Study Guide:* [`Module_01_Foundations.md`](./Module%201%20-%20Foundations/Module_01_Foundations.md)

**Goal:** Understand how Python reads instructions line by line, how values live in memory, how numbers behave in code, and how to turn math formulas into working Python expressions.

**Topics & Sub-contents:**
1. **How Python Runs Code & Your First Program**
   - Script mode (`.py` via `python3` or `uv run`) vs. interactive mode (REPL)
   - Using `print()` and writing clear comments (`#`)
2. **Variables & Memory Labels**
   - Variables as sticky name tags attached to objects in memory
   - Assignment (`=`) vs. equality (`==`), `snake_case` naming, tracing state changes
3. **Core Primitive Data Types & Floating-Point Precision**
   - `int`, `float`, `str`, `bool`, and `None` (missing/unset values)
   - **AI/ML Foundation:** Why binary floats have tiny rounding errors (`0.1 + 0.2 != 0.3`) and why probabilities/losses use `float`
4. **Type Inspection & Type Conversion (Casting)**
   - `type()`, `int()`, `float()`, `str()`, `bool()`
   - Why `"5" + "3"` is `"53"` while `5 + 3` is `8`
5. **User Input & Output Formatting**
   - `input()` (always returns `str`) and clean **f-strings** (`f"{value:.2f}"`, `f"{loss:.4f}"`)
6. **Operators, Precedence & Basic Math Formulas**
   - Arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), shorthand assignment (`+=`, `-=`, etc.)
   - Comparisons (`==`, `!=`, `<`, `<=`, `>`, `>=`, chained comparisons) & logical operators (`and`, `or`, `not`)
   - **AI/ML Foundation:** Expressing formulas like linear prediction (`y = w * x + b`) and min-max scaling cleanly with parentheses

**By the end of Module 01, you will understand:**
How Python executes expressions, how memory labels and primitive types behave (including float quirks), and how to translate everyday and ML-style arithmetic formulas into code.

---

### Module 02: Control Flow — Decisions, Loops & Training-Loop Logic
*Study Guide:* [`Module_02_Control_Flow.md`](./Module%202%20-%20Control%20Flow/Module_02_Control_Flow.md)

**Goal:** Teach your programs to branch on rules/thresholds and repeat operations automatically—the exact control structures behind data filtering and ML training loops.

**Topics & Sub-contents:**
1. **Boolean Logic & Truthiness**
   - Truthy vs. Falsy values (`0`, `0.0`, `""`, `None`, empty collections)
   - Short-circuit evaluation (`and` / `or`) to guard against division by zero or missing values
2. **Conditional Statements (`if`, `elif`, `else`)**
   - Indentation-defined blocks, mutually exclusive vs. independent checks, ordering `elif` thresholds
   - **AI/ML Foundation:** Turning continuous scores/probabilities into class labels (thresholding) and flattening nested checks
3. **`while` Loops (Condition-Controlled Repetition)**
   - Initialize -> test -> update; avoiding infinite loops; sentinel-controlled loops
   - **AI/ML Foundation:** Convergence loops (repeat while `error > tolerance` and `step < max_steps`)
4. **`for` Loops & `range()` (Count-Controlled & Sequence Repetition)**
   - Iterating over `range(start, stop, step)` and strings; running accumulators (sums, counts, means)
5. **Loop Control & Nested Loops**
   - `break` (early exit / early stopping), `continue` (skip invalid samples), loop `else` (`nobreak`)
   - **AI/ML Foundation:** Nested loops (e.g., outer epochs -> inner batches, or 2D grid traversal)

**By the end of Module 02, you will understand:**
How to trace branching logic, choose between `for` and `while`, use `break`/`continue`/`else` cleanly, and reason about nested and convergence-style loops.

---

### Module 03: Functions — Reusable Logic, Scope & Functional Tools
*Study Guide:* [`Module_03_Functions.md`](./Module%203%20-%20Functions/Module_03_Functions.md)

**Goal:** Break complex workflows into small, pure, testable functions—the building blocks of preprocessing pipelines, evaluation metrics, and model code.

**Topics & Sub-contents:**
1. **Why Functions Exist & Defining Functions**
   - DRY principle, `def`, calling functions, execution jump-and-return trace
2. **Parameters vs. Arguments**
   - Positional arguments, keyword arguments, default parameter values & ordering rules
3. **`return` vs. `print()`**
   - Why calculation functions must `return` values instead of only printing
   - Implicit `None`, early returns (guard clauses), returning multiple values (tuple unpacking preview)
4. **Variable Scope (Where Variables Live)**
   - Local vs. Global scope, avoiding `global` mutation (pure state updates), the **LEGB** lookup rule
5. **Writing Clean Functions & Type Hints Preview**
   - Single Responsibility Principle, docstrings (`"""..."""`)
   - **AI/ML Foundation:** Lightweight type annotations (`def scale(x: float, factor: float) -> float:`) for readable ML interfaces
6. **Flexible Arguments, `lambda` & Intro to Recursion**
   - `*args` and `**kwargs` (**AI/ML Foundation:** passing flexible model hyperparameters like `lr=0.001, epochs=10`)
   - `lambda` one-line functions (key functions for sorting & transforms)
   - Brief intro to **recursion** (base case + recursive step, and when loops are safer)

**By the end of Module 03, you will understand:**
How to architect modular programs out of clean, typed, documented functions, manage state safely across scopes, and handle flexible arguments.

---

### >>> MILESTONE PROJECT 1: Interactive CLI Contact Book or Dataset Metric Tool
*(Unlocked after Modules 01–03: Foundations, Control Flow, and Functions)*

- **Goal:** Build a menu-driven CLI application that runs continuously until the user exits (either a **Contact Book** or a **Numeric Metric Calculator** supporting running mean, min/max, normalization, and threshold scoring).
- **Logic Focus:** Main `while` loop, clean `if/elif/else` menu dispatch, input validation, and separating every action into a single-responsibility function with docstrings and type hints.

---

### Module 04: Core Data Structures, Strings, Stacks/Queues & Complexity Basics
*Study Guide:* [`Module_04_Core_Data_Structures.md`](./Module%204%20-%20Core%20Data%20Structures/Module_04_Core_Data_Structures.md)

**Goal:** Master Python's core collections, copying rules, LIFO/FIFO access patterns, and Big-O lookup trade-offs—critical for text preprocessing, feature representation, and ML engineering interviews.

**Topics & Sub-contents:**
1. **Strings in Depth & Text Preprocessing Basics**
   - Positive/negative indexing, slicing (`[start:stop:step]`), string immutability
   - Essential methods: `.strip()`, `.lower()`, `.upper()`, `.split()`, `.join()`, `.replace()`, `.find()`, `.startswith()`, `.endswith()`
   - **AI/ML Foundation:** Basic NLP text cleaning & whitespace tokenization
2. **Lists, 2D Matrices & Copying (`.copy()` vs. `copy.deepcopy()`)**
   - Creating, indexing, slicing, mutating (`.append()`, `.insert()`, `.extend()`, `.pop()`, `.remove()`, `del`), `.sort()` vs. `sorted()`
   - Nested lists (2D tables/matrices)
   - **Reference Trap & Copying:** Aliasing (`b = a`), shallow copy (`.copy()`), vs. `copy.deepcopy()`—and *why* `deepcopy()` has CPU/memory overhead and should only be used for nested mutable data
3. **Tuples (Ordered, Immutable Records)**
   - Packing, unpacking, single-element comma `(42,)`, fixed records (shapes like `(28, 28, 3)`, `(feature, label)` pairs, dict keys)
4. **Dictionaries (Hash-Based Key–Value Mappings)**
   - Conceptual hashing (`O(1)` instant lookup), `d[key]` vs. `d.get(key, default)`, `.keys()`/`.values()`/`.items()`, nested dicts (JSON-like records & word-to-ID vocabularies)
5. **Sets (Unique Items & Fast Membership)**
   - `set()` vs. `{}`, instant deduplication, fast `in` checks, Venn set math (`|`, `&`, `-`, `^`)
6. **Stacks (LIFO), Queues (FIFO) & Big-O Time Complexity Intuition**
   - **LIFO (Stack):** Using `list` with `.append()` and `.pop()` (call stack, undo history, DFS)
   - **FIFO (Queue):** Why `list.pop(0)` is slow (`O(n)`), and using **`collections.deque`** with `.append()` and `.popleft()` (`O(1)`) (task queues, BFS, sliding windows)
   - **Big-O Intuition:** `O(1)` dict/set lookup vs. `O(n)` list scan—why choosing the right structure matters at dataset scale
7. **Comprehensions (Pythonic Data Transformation)**
   - List, dict, and set comprehensions with filtering, and knowing when a plain `for` loop is clearer

**By the end of Module 04, you will understand:**
How to pick the right data structure for speed and safety, handle nested copies properly, use LIFO stacks and FIFO `deque` queues, and clean/transform data concisely.

---

### Stage 2: Software & Data Engineering in Python

---

### Module 05: File Handling, Data Formats, Modern Tooling (`uv`), Git & CLI Basics
**Goal:** Read and write real datasets safely (CSV, JSON, JSONL, Parquet), manage isolated Python environments with `uv`, keep API secrets out of Git, and master core Git + terminal workflows expected of every AI/ML Engineer and Data Scientist.

**Topics & Sub-contents:**
1. **Paths & Safe File I/O**
   - Relative vs. absolute paths with `pathlib.Path`
   - `open()` modes (`"r"`, `"w"`, `"a"`, `"x"`), UTF-8 encoding, and why `with` context managers prevent file leaks
   - Streaming line-by-line (memory-safe) vs. `.read()`
2. **Tabular, Nested & Columnar Formats: CSV, JSON, JSONL & Parquet**
   - Reading/writing CSV datasets with `csv.DictReader` / `csv.DictWriter`
   - Serializing structured configs & records with `json.load()` / `json.dump()` (`indent=2`)
   - **AI/ML Foundation:** **JSONL (JSON Lines)** (standard for LLM fine-tuning, eval datasets, and streaming logs) and conceptual intro to **Apache Parquet** (compressed columnar storage used across modern analytics & ML)
3. **Modern Python Project Management with `uv`**
   - Initializing projects (`uv init`), `pyproject.toml`, lockfiles (`uv.lock`), adding packages (`uv add`), syncing (`uv sync`), and running isolated scripts (`uv run`)
4. **Configuration, Secrets & Git/Shell Discipline**
   - Why you **never** hardcode API keys or commit large datasets/model weights
   - Loading secrets via `os.environ`, `.env` files (`python-dotenv`), and strict `.gitignore` rules
   - **Job-Market Essentials:** Git branches, clean commits, pull requests, resolving merge conflicts, and basic Linux/macOS shell commands (`grep`, `head`, `wc -l`, pipes, `curl`) for inspecting raw data files fast

**By the end of Module 05, you will understand:**
How to work with real TXT/CSV/JSON/JSONL datasets safely, structure reproducible `uv` projects, handle secrets securely, and collaborate cleanly with Git and the terminal.

---

### >>> MILESTONE PROJECT 2: Persistent Dataset Cleaner & JSONL/CSV Explorer
*(Unlocked after Modules 04–05: Core Data Structures, File I/O, JSONL, `uv`, and Git)*

- **Goal:** Build a `uv`-managed, Git-versioned CLI utility that loads a messy CSV or JSONL dataset, deduplicates records, normalizes text fields, filters rows by criteria, computes summary stats (counts, missing-value report, averages), and exports clean JSONL/CSV output.
- **Logic Focus:** Modeling records with dicts/sets, streaming files safely with `pathlib` + `with`, `.env` config discipline, and keeping transformations deterministic and repeatable.

---

### Module 06: Error Handling, Debugging, Packages, Testing (`pytest`) & Code Quality
**Goal:** Write resilient, reproducible engineering code that catches bad data cleanly, logs diagnostics properly, enforces code quality automatically, and verifies logic with `pytest`.

**Topics & Sub-contents:**
1. **Errors, Tracebacks & Targeted Exception Handling**
   - Reading tracebacks bottom-to-top (`ValueError`, `TypeError`, `KeyError`, `FileNotFoundError`, `ZeroDivisionError`)
   - `try` / `except` (specific exceptions only), `else`, `finally`, `raise`, and custom exception classes
2. **Debugging & Structured Logging**
   - Hypothesis-driven debugging, `f"{var=}"`, IDE breakpoints & `pdb`
   - Using Python's `logging` module (`INFO`, `WARNING`, `ERROR`) instead of scattered `print()` statements
3. **Modules, Packages & Production Repo Layout**
   - Multi-file organization (`src/`, `tests/`), imports & aliases, `if __name__ == "__main__":`, `__init__.py`
4. **Automated Testing with `pytest` & Code Quality Tooling**
   - Assertions (`assert`), edge cases & floating-point results (`pytest.approx`), `pytest.raises`, fixtures, and mocking external calls (`unittest.mock`)
   - **2026+ SWE Standard:** Linting/formatting with **`ruff`** and static type checking with **`mypy` / `pyright`** (plus `pre-commit` hooks)
5. **Reproducibility & Standard Library Essentials**
   - **AI/ML Foundation:** Controlling randomness with `random.seed()` so experiments are repeatable
   - `math`, `statistics`, `datetime`, `argparse` / `typer` for clean CLI experiment flags

**By the end of Module 06, you will understand:**
How to prevent silent failures on messy data, organize multi-file Python packages, enforce lint/type cleanliness with `ruff` & `mypy`, and back your code with fast automated `pytest` tests.

---

### Module 07: Object-Oriented Programming (OOP) for ML Systems
**Goal:** Master OOP through the exact patterns used inside `scikit-learn` estimators, PyTorch `Dataset` / `nn.Module` classes, and production AI services—and see how they map directly to Java OOP.

**Topics & Sub-contents:**
1. **Classes, Instances & State**
   - Class (blueprint) vs. instance; `__init__`, `self`, instance vs. class attributes
   - Instance methods, `@classmethod`, `@staticmethod`
2. **Encapsulation & Validation**
   - Protecting invariants (`_internal` conventions, `@property` & setters)
3. **Inheritance, Polymorphism, Composition & Interfaces (`ABC` / `Protocol`)**
   - Parent/child classes, `super()`, method overriding (e.g., inheriting from `nn.Module` or base `Estimator`)
   - **Composition over Inheritance** ("has-a" pipelines combining a tokenizer + model + retriever)
   - **Java-to-Python Bridge:** `abc.ABC` (`@abstractmethod`) and `typing.Protocol` (Python's equivalent of Java's `abstract class` and `interface`!)
4. **ML-Critical Dunder (Special) Methods**
   - `__repr__` & `__str__` for clear debugging
   - **`__len__` & `__getitem__`** (how PyTorch `Dataset` enables indexing and `len(ds)`)
   - **`__call__`** (making an object callable like a function: `output = model(x)`!)
   - `__eq__`, `__lt__`
5. **Configuration & Data Containers with `@dataclass`**
   - Clean, typed experiment/hyperparameter configs (`@dataclass` with defaults and `frozen=True` — Python's counterpart to Java `record`s!)

**By the end of Module 07, you will understand:**
How real ML libraries design classes, why `model(x)` and `dataset[i]` work under the hood, and how to separate core ML logic from CLI/API code.

---

### >>> MILESTONE PROJECT 3: Pure-Python Mini ML Pipeline Framework
*(Unlocked after Modules 06–07: Error Handling, Packages, `pytest`, `ruff`, and OOP)*

- **Goal:** Architect a mini `scikit-learn`/PyTorch-style library in pure Python featuring:
  - A `Dataset` class implementing `__len__` and `__getitem__`
  - A `MinMaxScaler` class implementing `.fit(data)` and `.transform(data)` (raising custom `NotFittedError` if called out of order!)
  - A `LinearModel` class implementing `__call__(x)` and configurable via `@dataclass(frozen=True)`
  - Structured logging, JSON config loading, `ruff` + `mypy` checks, and a full `pytest` test suite.

---

### Module 08: Pythonic, Memory-Efficient & Async Python
**Goal:** Master the advanced Python features that separate script writers from production AI/ML engineers: streaming huge datasets with generators, validating LLM outputs with Pydantic v2, and parallelizing slow I/O & CPU tasks.

**Topics & Sub-contents:**
1. **First-Class Functions, Closures & Decorators**
   - Functions as objects, closures, `@decorator` syntax, `functools.wraps`
   - Practical AI/ML decorators: `@timer`, `@retry` with exponential backoff (for flaky LLM/HTTP APIs), `@functools.lru_cache`
2. **Iterators & Generators (`yield`) for Large-Scale Data**
   - Iteration protocol (`__iter__`, `__next__`, `StopIteration`)
   - **AI/ML Foundation:** Lazy evaluation with `yield` and generator expressions—streaming multi-GB datasets & mini-batches without running out of RAM
3. **Context Managers (`with`)**
   - `__enter__` / `__exit__` and `@contextlib.contextmanager`
   - **AI/ML Foundation:** How patterns like `with torch.no_grad():` and temporary resource/timer scopes work under the hood
4. **Pythonic Helpers & `collections`**
   - `enumerate()`, `zip()`, `any()`, `all()`, `sorted(..., key=...)`
   - `Counter`, `defaultdict`, `deque`, `itertools` (batching with `itertools.batched`)
5. **Type Hinting & Data Validation with `Pydantic` v2**
   - Static types (`list[float]`, `dict[str, Any]`, `str | None`, `Callable`, `Protocol`)
   - **AI/ML Foundation:** Validating configs, FastAPI payloads, and structured LLM JSON outputs with **`Pydantic` `BaseModel`** & `Field` constraints
6. **Concurrency & Parallelism (`asyncio`, `httpx`, `threading`, `multiprocessing`)**
   - I/O-bound vs. CPU-bound tasks and the GIL (plus awareness of modern free-threaded Python builds)
   - **`asyncio` (`async`/`await`, `asyncio.gather`, semaphores for rate limits) + `httpx.AsyncClient`** for making dozens of concurrent LLM/REST API calls fast
   - **`multiprocessing` / `concurrent.futures`** for parallel CPU data preprocessing

**By the end of Module 08, you will understand:**
How to stream huge datasets lazily, validate messy inputs and LLM schemas with Pydantic v2, write retry/timing decorators, and speed up both API-heavy and CPU-heavy Python pipelines.

---

### Stage 3: Data Science, SQL, Statistics & Classical Machine Learning

---

### Module 09: Math in Code & Modern Scientific Computing (`NumPy`, `Pandas`, `Polars`, EDA)
**Goal:** Move from slow Python loops to fast, vectorized numerical computing, build practical linear algebra/calculus intuition in code, and master modern DataFrame engineering with **both `Pandas` and Apache Arrow–backed `Polars`**.

**Topics & Sub-contents:**
1. **NumPy & Vectorized Linear Algebra in Code**
   - `ndarray` creation, `dtype`, `shape`, reshaping, indexing, slicing, boolean masks
   - **Vectorization & Broadcasting:** Why NumPy runs 50–100× faster than Python `for` loops
   - **ML Math Foundations in Code:** Vectors, matrices, dot products (`@`), norms ($L_1$/$L_2$), cosine similarity, projections, numerical gradients (finite differences -> calculus intuition for backprop), reproducible RNG (`np.random.default_rng`)
2. **Modern Tabular Data Engineering: `Pandas` & `Polars`**
   - **`Pandas` (Industry Legacy & Ecosystem Standard):** `Series` & `DataFrame`, reading CSV/Parquet/JSON, `.loc`/`.iloc`, handling `NaN`/duplicates/dtypes, `.groupby()`, joins/merges, datetime features
   - **`Polars` (2026+ High-Performance Default):** Built on Apache Arrow, multi-threaded execution, **LazyFrames (`.scan_parquet()` -> query optimization -> `.collect()`)**, expressions API—handling multi-GB tables effortlessly on a laptop
3. **Data Visualization, EDA & Notebook-to-Production Discipline**
   - `Matplotlib`, `Seaborn`, and interactive charts (`Plotly`) for distributions, boxplots, scatter plots, correlation heatmaps, class imbalance, and loss curves
   - Spotting outliers, skewed features, missingness patterns (MCAR/MAR/MNAR), and target leakage visually
   - **Engineering Discipline:** Using **Jupyter / Marimo** notebooks for exploration, then refactoring reusable transformations into tested `.py` modules

**By the end of Module 09, you will understand:**
How ML represents data as vectors/matrices/tables, how to write fast vectorized NumPy and lazy Polars/Pandas pipelines, and how to run structured Exploratory Data Analysis without trapping production logic in messy notebooks.

---

### Module 10: SQL (`PostgreSQL` & `DuckDB`), Statistics & Experimentation (A/B Testing)
**Goal:** Master the two pillars most frequently tested in **Data Scientist** interviews and essential for **ML Engineers**: **advanced analytical SQL** and **statistical inference / experimentation**.

**Topics & Sub-contents:**
1. **Analytical SQL Mastery (`PostgreSQL` & `DuckDB`)**
   - Joins (`INNER`, `LEFT`, `ANTI`/`SEMI` patterns), `GROUP BY` + `HAVING`, `CASE WHEN`, NULL traps
   - **Interview-Critical SQL:** **CTEs (`WITH`)**, **Window Functions** (`ROW_NUMBER()`, `RANK()`, `LAG()`/`LEAD()`, rolling `AVG() OVER (PARTITION BY ... ORDER BY ... ROWS BETWEEN ...)`), funnel/cohort/retention queries, and basic query plan intuition (`EXPLAIN`)
   - **`DuckDB` in Python (The Modern Local Analytics Engine):** Running blazing-fast SQL directly over local CSV, JSONL, and multi-GB Parquet files—and seamlessly converting query results to `Polars` / `Pandas` / `NumPy`!
2. **Probability & Inferential Statistics in Python (`scipy.stats`, `statsmodels`)**
   - Key distributions (Normal, Bernoulli, Binomial, Poisson, Log-Normal), Central Limit Theorem, Bayes' Theorem intuition
   - Point estimates vs. **Confidence Intervals** & **Bootstrapping** (non-parametric resampling in NumPy!)
   - **Hypothesis Testing:** Null/alternative hypotheses, p-values (and what they do *and do not* mean!), Type I/II errors, t-tests, chi-square tests, Mann-Whitney U, multiple-testing correction (Bonferroni / Benjamini-Hochberg)
3. **Experimentation (A/B Testing) & Causal Thinking**
   - Designing an A/B test end-to-end: north-star & guardrail metrics, Minimum Detectable Effect (MDE), **power & sample-size calculation**, randomization unit, and **Sample Ratio Mismatch (SRM)** sanity checks
   - Pitfalls: peeking problem, novelty/primacy effects, network interference, Simpson's paradox
   - **Causal Inference Intuition:** Correlation vs. causation, confounders, selection bias, and awareness of observational methods (Difference-in-Differences, Propensity Score Matching)

**By the end of Module 10, you will understand:**
How to query large analytical datasets with production-grade SQL and DuckDB, design and evaluate rigorous A/B tests, and avoid statistical traps when making data-driven product or model decisions.

---

### Module 11: Classical Machine Learning, Time Series & Explainability (`scikit-learn`, `XGBoost`, `SHAP`)
**Goal:** Master the complete end-to-end supervised, unsupervised, and time-series ML workflow—with strict discipline around preventing leakage, tuning models, and explaining predictions transparently.

**Topics & Sub-contents:**
1. **Core ML Workflow & Preventing Data Leakage**
   - Supervised (Regression, Classification) vs. Unsupervised (Clustering, Dimensionality Reduction)
   - Train / Validation / Test splits, **Stratified splits**, **Group splits** (preventing same user/entity across splits!), and **Temporal splits** (never leak future data into the past!)
   - **Golden Rule:** Fit scalers/encoders/imputers **only on training folds**, never on validation/test data!
   - Bias-Variance tradeoff (Underfitting vs. Overfitting)
2. **Leak-Free Preprocessing with `Pipeline` & `ColumnTransformer`**
   - Combining numerical imputation/scaling, categorical encoding (One-Hot, Ordinal, Target Encoding), and custom transformers inside `scikit-learn` `Pipeline`
3. **Core Algorithms (How They Think & When to Use Each)**
   - **Linear & Regularized:** Linear Regression, Ridge ($L_2$) / Lasso ($L_1$), Logistic Regression
   - **Tree & Ensemble Models (Tabular Kings):** Decision Trees, Random Forests, **Gradient Boosted Trees (`XGBoost`, `LightGBM`, `CatBoost`)**
   - **Unsupervised:** K-Means, HDBSCAN/DBSCAN intuition, PCA & UMAP intuition
   - **Time-Series Basics:** Trend/seasonality, lag & rolling features (computed safely without lookahead!), `TimeSeriesSplit`, MAE/MAPE/WAPE evaluation
4. **Evaluation Metrics, Calibration & Error Analysis**
   - Regression: MAE, MSE, RMSE, $R^2$, residual diagnostics
   - Classification: Confusion Matrix, Precision, Recall, F1, **ROC-AUC vs. PR-AUC** (for rare-event/fraud/imbalanced classes!), **probability calibration** & threshold tuning tied to business cost
5. **Cross-Validation, Tuning, Explainability (`SHAP`) & Persistence**
   - Stratified/Group/TimeSeries k-Fold CV & hyperparameter optimization (`RandomizedSearchCV`, **`Optuna`**)
   - **Explainability & Responsible AI:** Permutation importance, **`SHAP` values** (global & per-prediction explanations), slice-based error & fairness checks (essential for regulated EU/enterprise ML!)
   - Saving/loading pipelines (`joblib`, `skops`) & preview of exporting models to **ONNX**

**By the end of Module 11, you will understand:**
How to build, validate, tune, explain, and diagnose classical and time-series ML models without leakage—and why well-engineered gradient-boosted trees still dominate structured tabular problems.

---

### >>> MILESTONE PROJECT 4: End-to-End Tabular ML & Analytics System
*(Unlocked after Modules 09–11: Scientific Python, SQL/DuckDB, Statistics & Classical ML)*

- **Goal:** Solve a real-world tabular or forecasting problem (e.g., customer churn, credit risk, demand forecasting, or fraud detection) from raw data to an explained, tested model artifact.
- **Core Features:**
  - Feature extraction using **SQL + `DuckDB`** and fast transformations in **`Polars` / `Pandas`**
  - Reproducible EDA + statistical checks (distributions, drift/leakage checks, significance tests)
  - Leak-free `ColumnTransformer` + `Pipeline` comparing a linear baseline against tuned **`XGBoost`/`LightGBM`** via proper CV (Stratified, Group, or Temporal)
  - **SHAP explainability**, slice error analysis, and a concise business impact summary
  - Saved model artifact + CLI prediction script verified by `pytest`.

---

### Stage 4: Deep Learning, Applied AI (LLMs, RAG, Agents, MCP) & Production MLOps

---

### Module 12: Deep Learning, PyTorch Engineering & Fine-Tuning
**Goal:** Understand how neural networks learn under the hood, write clean idiomatic PyTorch code, fine-tune open-weight pretrained models efficiently with **LoRA/QLoRA**, and export models to **ONNX** for cross-language production serving.

**Topics & Sub-contents:**
1. **PyTorch Tensors & Hardware Acceleration**
   - Creating & reshaping tensors, NumPy interop, moving tensors & models cleanly to GPU (`cuda`) or Apple Silicon (`mps`)
2. **How Neural Networks Learn (Autograd, Calculus & Backpropagation)**
   - Forward pass, loss functions (`MSELoss`, `CrossEntropyLoss`, `BCEWithLogitsLoss`), activation functions (`ReLU`, `GELU`, `SiLU`, `Sigmoid`, `Softmax`)
   - Chain rule & automatic differentiation (`requires_grad=True`, `.backward()`), gradient descent & optimizers (`SGD`, `AdamW`)
3. **PyTorch Architecture & Data Pipelines**
   - Subclassing `nn.Module` (`__init__` + `forward`)
   - Custom `Dataset` (`__len__`, `__getitem__`) & `DataLoader` (batching, shuffling, `collate_fn`, workers)
4. **The Canonical Training & Evaluation Loop**
   - Training step: `optimizer.zero_grad()` -> `preds = model(x)` -> `loss.backward()` -> gradient clipping -> `optimizer.step()`
   - Validation step: `model.eval()` + `with torch.inference_mode():` (modern faster successor to `torch.no_grad()`)
   - Regularization & diagnostics: Dropout, LayerNorm/BatchNorm, Weight Decay, LR Schedulers (warmup + cosine), Early Stopping, mixed precision (`bf16`/`fp16`), saving/loading `state_dict` / `safetensors`
5. **Modern Architectures, Fine-Tuning (`PEFT/LoRA`) & Inference Bridge (`ONNX`)**
   - Intuition behind CNNs (vision), **Dense Embeddings**, **Transformers** (self-attention, KV-cache intuition), and **Multimodal (Vision-Language)** models
   - Hugging Face `transformers`, `datasets`, & `accelerate` for loading pretrained models
   - **2026+ Practical Fine-Tuning:** Parameter-Efficient Fine-Tuning (**PEFT / LoRA / QLoRA**) and **Quantization (INT8 / INT4 / FP8)** so you can adapt open-weight models on realistic hardware
   - **Python -> Java Production Bridge:** Exporting trained PyTorch / `scikit-learn` models to **`.onnx`** via `torch.onnx.export` / `skl2onnx` and verifying parity with `onnxruntime`!

**By the end of Module 12, you will understand:**
How neural networks compute gradients and update weights, how to write bug-free PyTorch training loops, how to fine-tune open-weight Transformers with LoRA instead of training from scratch, and how to export models cleanly to ONNX.

---

### Module 13: Applied AI Engineering — LLMs, Hybrid RAG, Stateful Agents & MCP
**Goal:** Engineer reliable, grounded LLM applications and autonomous tool-using agents built on modern open standards (**Pydantic structured outputs, Hybrid RAG, MCP, and stateful agent workflows**).

**Topics & Sub-contents:**
1. **Working with LLM APIs, Context Engineering & Structured Outputs**
   - Tokenization, context windows, temperature, system prompts, prompt caching, latency/cost economics
   - Calling LLM APIs asynchronously (`asyncio` + `httpx`), handling rate limits, retries, timeouts, and token streaming (SSE)
   - Enforcing deterministic **Structured JSON Outputs** using **Pydantic v2** schemas (never fragile regex parsing!)
2. **Embeddings, Vector Databases & Production Hybrid RAG**
   - Semantic embeddings, cosine similarity, dense vs. sparse (`BM25`) retrieval
   - Building a production RAG pipeline: document ingestion/parsing, semantic/hierarchical chunking, vector stores (`pgvector`, Qdrant, LanceDB, or Chroma), **hybrid search + Reciprocal Rank Fusion (RRF) + cross-encoder reranking**, and grounded citations
3. **Tool Calling & the Model Context Protocol (MCP)**
   - Function/tool calling schemas, input validation, error recovery when tools fail
   - **2026+ Open Standard — MCP (Model Context Protocol):** Understanding MCP architecture (Hosts, Clients, Servers — Tools, Resources, Prompts), building a Python MCP server to securely expose databases/APIs to any compatible AI model or IDE
4. **Stateful Agentic Workflows & Guardrails**
   - Moving beyond linear chains to **stateful / graph-based agents** (state, short/long-term memory, routing, reflection, human-in-the-loop approvals — e.g., `LangGraph` or clean custom state machines)
   - **Production Safety & Guardrails:** Max-step & token-budget caps, prompt-injection defense, PII redaction, least-privilege tool permissions, and graceful fallbacks

**By the end of Module 13, you will understand:**
How to engineer grounded hybrid RAG pipelines, expose tools cleanly via MCP, orchestrate bounded stateful agents with structured outputs, and protect AI apps against real-world failure modes.

---

### Module 14: Evals, Observability, MLOps & Production Deployment
**Goal:** Turn models and AI agents into trustworthy, observable, continuously tested production services that meet real enterprise engineering and compliance expectations.

**Topics & Sub-contents:**
1. **Systematic AI & ML Evaluation (Evals — The New Unit Tests)**
   - Why "vibes" fail in production: curating golden eval datasets (JSONL) and synthetic edge cases
   - Retrieval metrics (`Recall@k`, `Precision@k`, `MRR`, `NDCG`)
   - Code-based deterministic graders (schema validity, tool-call accuracy, latency/cost assertions) + **LLM-as-a-Judge** rubrics (groundedness, faithfulness, hallucination checks) calibrated against human labels
2. **Observability, Tracing & Experiment Tracking**
   - Experiment & artifact tracking (**`MLflow`** / Weights & Biases) for datasets, parameters, prompts, and models
   - **Online AI Tracing (`Langfuse` / `Arize Phoenix` / `MLflow Tracing` / OpenTelemetry):** Tracing multi-step RAG & agent spans, token usage, latency percentiles (`p50`/`p95`), cost-per-request, and failure clustering
3. **High-Performance Model & AI Serving**
   - Exposing ML models & AI workflows as async HTTP APIs with **`FastAPI`** + Pydantic request/response schemas + health checks
   - Understanding modern inference engines (**`vLLM`** for open-weight LLMs with continuous batching; **`ONNX Runtime`** for low-latency ML in Python or Java!)
4. **Packaging, CI/CD, Cloud & Governance**
   - Reproducible multi-stage **Docker** containers (`Dockerfile` + `uv sync --frozen`)
   - **CI/CD with GitHub Actions:** Automatically running `ruff`, `mypy`, `pytest`, and offline eval regression suites on every Pull Request
   - Cloud deployment mental model (containers, object storage S3/GCS, managed Postgres/`pgvector`, GPU vs. CPU serving)
   - Production monitoring (data drift, target drift, prompt regression) & **EU AI Act / AI Governance** essentials (risk tiers, transparency, audit logs, human oversight)

**By the end of Module 14, you will understand:**
How to quantitatively evaluate and trace ML and LLM systems, ship reproducible FastAPI + Docker services backed by automated CI/CD, and operate AI responsibly in production.

---

### >>> MILESTONE PROJECT 5 (Capstone): Production AI / ML / Data Science Service
*(Unlocked after Modules 12–14: Deep Learning, Applied AI/MCP, Evals & MLOps)*

Ship a complete, documented, GitHub-ready system end to end with **Docker + `uv` + `pytest` + CI (GitHub Actions) + Evaluation Report**. Choose the track matching your primary career target (or combine tracks!):

- **Track A — Applied AI / Agent Engineer:**
  A **Domain-Specific Hybrid RAG & MCP Tool-Calling Assistant** featuring Pydantic structured outputs, async LLM calls (`asyncio`), an MCP tool server, bounded stateful agent logic, tracing/cost logging, an automated JSONL offline eval suite measuring groundedness/latency/cost, served via `FastAPI` + `Docker`.
- **Track B — Machine Learning / Deep Learning Engineer:**
  A **Fine-Tuned PyTorch / Hugging Face Model Service (LoRA/Transfer Learning)** with reproducible training & experiment tracking (`MLflow`), exported to **ONNX** (bonus: benchmark inference in Python `FastAPI` **and** in your Java 21 `ONNX Runtime` microservice from `Java Journey` Milestone 18!), packaged with `Docker` + CI.
- **Track C — Data Scientist:**
  An **End-to-End Decision Science & Predictive Platform** using **SQL + `DuckDB` + `Polars`** over a realistic multi-table dataset, combining a rigorous **A/B experiment / causal analysis**, a tuned leak-free **GBDT model with `SHAP` explainability**, and a lightweight **FastAPI + interactive dashboard (Streamlit/Marimo)** translating technical metrics into clear business recommendations.

---

*Roadmap upgraded for 2026+ AI/ML Engineer & Data Scientist readiness! Open any completed guide (`Module_01_Foundations.md` through `Module_04_Core_Data_Structures.md`) or ask for **Module 05** whenever you're ready.*
