# Python Journey: From Absolute Beginner to AI & ML Engineer

Welcome to your **Python to AI & ML Engineer Roadmap**! This curriculum starts from **zero prior coding experience** and takes you step-by-step from core Python logic all the way to building, evaluating, and deploying **Machine Learning models, Deep Learning networks, and Applied AI (LLM / RAG / Agent) systems**.

Our focus stays consistent at every stage: **understand *how* and *why* the logic works**—from memory labels and loops in Module 01–02 to vectorized tensors, gradient descent, and production AI services in Modules 09–12.

---

## How This Curriculum Works

1. **Modules (`Module_XX_<Name>.md`):** Concise, practical study guides with plain-English analogies, execution traces, clean code examples, AI/ML connections, common mistakes, and difficulty-graded assignments (**Easy**, **Medium**, **Logic Challenges**).
2. **Milestone Projects (5 Checkpoints):** After each major stage, you build a complete, portfolio-worthy project before leveling up.
3. **Modern Environment Tooling (`uv`):** Use [`uv_Setup_and_Starter_Guide.md`](./uv_Setup_and_Starter_Guide.md) to manage Python versions, scripts, and project dependencies cleanly from day one.

---

## Curriculum Overview

| Stage | Module / Milestone | Focus |
| :--- | :--- | :--- |
| **Stage 1: Core Python** | **Module 01: Foundations** | How Python thinks, variables, numeric/primitive types, float precision, I/O, operators |
| **Stage 1: Core Python** | **Module 02: Control Flow** | Decisions (`if/elif/else`), thresholds, `while`/`for` loops, nested & early-stopping loops |
| **Stage 1: Core Python** | **Module 03: Functions** | Reusable logic, parameters, `return`, LEGB scope, type hints preview, `*args`/`**kwargs`, `lambda`, recursion |
| **Checkpoint 1** | **Milestone Project 1** | **Interactive Menu-Driven CLI Contact Book / Metric Calculator** |
| **Stage 1: Core Python** | **Module 04: Core Data Structures & Algorithms Basics** | Strings & text prep, lists & 2D matrices, shallow vs. `deepcopy`, tuples, dicts, sets, **LIFO/FIFO (`deque`)**, **Big-O intuition**, comprehensions |
| **Stage 2: Engineering** | **Module 05: File I/O, Data Formats & `uv` Tooling** | `pathlib`, TXT, CSV, JSON, **JSONL** (LLM datasets), `uv` projects, `.env` secrets |
| **Checkpoint 2** | **Milestone Project 2** | **Persistent Dataset Cleaner & JSONL/CSV Explorer** |
| **Stage 2: Engineering** | **Module 06: Error Handling, Debugging, Modules & Testing** | Tracebacks, `try/except`, `logging`, multi-file packages, `pytest`, **reproducibility & random seeds** |
| **Stage 2: Engineering** | **Module 07: OOP for ML Systems** | Classes, encapsulation, inheritance vs. composition, **`__len__`/`__getitem__`/`__call__`** (PyTorch pattern), `@dataclass` configs |
| **Checkpoint 3** | **Milestone Project 3** | **Pure-Python Mini ML Pipeline Framework (OOP + `pytest`)** |
| **Stage 2: Engineering** | **Module 08: Pythonic, Streaming & Async Python** | Iterators, **generators (`yield`)** for large datasets, decorators, context managers, **type hints & Pydantic**, `asyncio` & `multiprocessing` |
| **Stage 3: Data & ML** | **Module 09: Math & Scientific Python (`NumPy`, `Pandas`, `Polars`)** | Linear algebra & stats in code, `NumPy` vectorization/broadcasting, DataFrames, feature engineering, EDA plots (`Matplotlib`/`Seaborn`) |
| **Stage 3: Data & ML** | **Module 10: Classical Machine Learning (`scikit-learn`)** | Train/val/test splits, preventing data leakage, `Pipeline`, regression/classification/clustering, metrics, cross-validation, tuning |
| **Checkpoint 4** | **Milestone Project 4** | **End-to-End Tabular ML System** |
| **Stage 4: Deep Learning & AI** | **Module 11: Deep Learning & PyTorch Engineering** | Tensors, GPU/MPS, autograd, `nn.Module`, `Dataset`/`DataLoader`, training loops, regularization, transfer learning & Hugging Face |
| **Stage 4: Deep Learning & AI** | **Module 12: Applied AI (LLMs, RAG, Agents), Evals & MLOps** | LLM APIs, Pydantic structured outputs, embeddings & RAG, tool-calling agents, systematic evals, **FastAPI**, Docker & monitoring |
| **Checkpoint 5** | **Milestone Project 5 (Capstone)** | **Production AI / ML Service (FastAPI + Docker + Eval Suite)** |

---

## Detailed Roadmap

---

### Stage 1: Core Python Foundations

---

### Module 01: Foundations — How Python Thinks, Variables, Data Types & Operators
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

### Module 05: File Handling, Data Formats & Modern Environment Tooling (`uv`)
**Goal:** Read and write real datasets on disk safely (including LLM-standard JSONL), manage isolated Python environments with `uv`, and keep API secrets out of source code.

**Topics & Sub-contents:**
1. **Paths & Safe File I/O**
   - Relative vs. absolute paths with `pathlib.Path`
   - `open()` modes (`"r"`, `"w"`, `"a"`, `"x"`), UTF-8 encoding, and why `with` context managers prevent file leaks
   - Reading line-by-line (memory-safe) vs. `.read()`
2. **Tabular & Structured Formats: CSV, JSON & JSONL**
   - Reading/writing CSV datasets with `csv.DictReader` / `csv.DictWriter`
   - Serializing structured configs & records with `json.load()` / `json.dump()` (`indent=2`)
   - **AI/ML Foundation:** **JSONL (JSON Lines)**—one JSON object per line, the industry standard for LLM fine-tuning, eval datasets, and streaming logs
3. **Modern Python Project Management with `uv`**
   - Initializing projects (`uv init`), `pyproject.toml`, lockfiles (`uv.lock`), adding packages (`uv add`), syncing (`uv sync`), and running isolated scripts (`uv run`)
4. **Configuration & Secrets Management**
   - Why you **never** hardcode API keys in `.py` files
   - Loading secrets via `os.environ` and `.env` files + `.gitignore` discipline

**By the end of Module 05, you will understand:**
How to work with real TXT/CSV/JSON/JSONL datasets safely, structure reproducible `uv` projects, and handle API keys securely.

---

### >>> MILESTONE PROJECT 2: Persistent Dataset Cleaner & JSONL/CSV Explorer
*(Unlocked after Modules 04–05: Core Data Structures, File I/O, JSONL, and `uv`)*

- **Goal:** Build a `uv`-managed CLI utility that loads a messy CSV or JSONL dataset, deduplicates records, normalizes text fields, filters rows by criteria, computes summary stats (counts, missing-value report, averages), and exports clean JSONL/CSV output.
- **Logic Focus:** Modeling records with dicts/sets, streaming files safely with `pathlib` + `with`, and keeping transformations clean and repeatable.

---

### Module 06: Error Handling, Debugging, Modules, Logging & Testing (`pytest`)
**Goal:** Write resilient, reproducible engineering code that catches bad data cleanly, logs diagnostics properly, and verifies logic automatically with `pytest`.

**Topics & Sub-contents:**
1. **Errors, Tracebacks & Targeted Exception Handling**
   - Reading tracebacks bottom-to-top (`ValueError`, `TypeError`, `KeyError`, `FileNotFoundError`, `ZeroDivisionError`)
   - `try` / `except` (specific exceptions only), `else`, `finally`, `raise`, and custom exception classes
2. **Debugging & Structured Logging**
   - Hypothesis-driven debugging, `f"{var=}"`, IDE breakpoints & `pdb`
   - Using Python's `logging` module (`INFO`, `WARNING`, `ERROR`) instead of scattered `print()` statements
3. **Modules, Packages & Repo Layout**
   - Multi-file organization (`src/`, `tests/`), imports & aliases, `if __name__ == "__main__":`, `__init__.py`
4. **Automated Testing with `pytest`**
   - Assertions (`assert`), testing edge cases & floating-point results (`pytest.approx`), `pytest.raises`, fixtures, and mocking external calls (`unittest.mock`)
5. **Reproducibility & Standard Library Essentials**
   - **AI/ML Foundation:** Controlling randomness with `random.seed()` so experiments are repeatable
   - `math`, `statistics`, `datetime`, `argparse` for CLI experiment flags

**By the end of Module 06, you will understand:**
How to prevent silent failures on messy data, organize multi-file Python packages, debug methodically, and back your code with fast automated `pytest` tests.

---

### Module 07: Object-Oriented Programming (OOP) for ML Systems
**Goal:** Master OOP through the exact patterns used inside `scikit-learn` estimators, PyTorch `Dataset` / `nn.Module` classes, and production AI services.

**Topics & Sub-contents:**
1. **Classes, Instances & State**
   - Class (blueprint) vs. instance; `__init__`, `self`, instance vs. class attributes
   - Instance methods, `@classmethod`, `@staticmethod`
2. **Encapsulation & Validation**
   - Protecting invariants (`_internal` conventions, `@property` & setters)
3. **Inheritance, Polymorphism & Composition**
   - Parent/child classes, `super()`, method overriding (e.g., inheriting from `nn.Module` or base `Estimator`)
   - **Composition over Inheritance** ("has-a" pipelines combining a tokenizer + model + retriever)
4. **ML-Critical Dunder (Special) Methods**
   - `__repr__` & `__str__` for clear debugging
   - **`__len__` & `__getitem__`** (how PyTorch `Dataset` enables indexing and `len(ds)`)
   - **`__call__`** (making an object callable like a function: `output = model(x)`!)
   - `__eq__`, `__lt__`
5. **Configuration & Data Containers with `@dataclass`**
   - Clean, typed experiment/hyperparameter configs (`@dataclass` with defaults and `frozen=True`)

**By the end of Module 07, you will understand:**
How real ML libraries design classes, why `model(x)` and `dataset[i]` work under the hood, and how to separate core ML logic from CLI/API code.

---

### >>> MILESTONE PROJECT 3: Pure-Python Mini ML Pipeline Framework
*(Unlocked after Modules 06–07: Error Handling, Packages, `pytest`, and OOP)*

- **Goal:** Architect a mini `scikit-learn`/PyTorch-style library in pure Python featuring:
  - A `Dataset` class implementing `__len__` and `__getitem__`
  - A `MinMaxScaler` class implementing `.fit(data)` and `.transform(data)` (raising custom `NotFittedError` if called out of order!)
  - A `LinearModel` class implementing `__call__(x)` and configurable via `@dataclass`
  - Logging, JSON config loading, and a full `pytest` test suite.

---

### Module 08: Pythonic, Memory-Efficient & Async Python
**Goal:** Master the advanced Python features that separate script writers from production AI/ML engineers: streaming huge datasets with generators, validating LLM outputs with Pydantic, and parallelizing slow I/O & CPU tasks.

**Topics & Sub-contents:**
1. **First-Class Functions, Closures & Decorators**
   - Functions as objects, closures, `@decorator` syntax, `functools.wraps`
   - Practical AI/ML decorators: `@timer`, `@retry` (for flaky LLM/HTTP APIs), `@functools.lru_cache`
2. **Iterators & Generators (`yield`) for Large-Scale Data**
   - Iteration protocol (`__iter__`, `__next__`, `StopIteration`)
   - **AI/ML Foundation:** Lazy evaluation with `yield` and generator expressions—streaming multi-GB datasets & mini-batches without running out of RAM
3. **Context Managers (`with`)**
   - `__enter__` / `__exit__` and `@contextlib.contextmanager`
   - **AI/ML Foundation:** How patterns like `with torch.no_grad():` and temporary timers work under the hood
4. **Pythonic Helpers & `collections`**
   - `enumerate()`, `zip()`, `any()`, `all()`, `sorted(..., key=...)`
   - `Counter`, `defaultdict`, `deque`, `itertools` (batching with `itertools.batched`)
5. **Type Hinting & Data Validation with `Pydantic`**
   - Static types (`list[float]`, `dict[str, Any]`, `str | None`, `Callable`, `Protocol`)
   - **AI/ML Foundation:** Validating configs, API payloads, and structured LLM JSON outputs with **`Pydantic` `BaseModel`**
6. **Concurrency & Parallelism (`asyncio`, `threading`, `multiprocessing`)**
   - I/O-bound vs. CPU-bound tasks and the GIL
   - **`asyncio` (`async`/`await`, `asyncio.gather`)** for making dozens of concurrent LLM/REST API calls fast
   - **`multiprocessing` / `concurrent.futures`** for parallel CPU data preprocessing

**By the end of Module 08, you will understand:**
How to stream huge datasets lazily, validate messy inputs with Pydantic, write retry/timing decorators, and speed up both API-heavy and CPU-heavy Python pipelines.

---

### Stage 3: Scientific Computing & Classical Machine Learning

---

### Module 09: Math Intuition & Scientific Computing (`NumPy`, `Pandas`/`Polars`, Visualization)
**Goal:** Move from slow Python loops to fast, vectorized numerical computing and learn to explore, clean, and engineer features from real-world tabular datasets.

**Topics & Sub-contents:**
1. **NumPy & Vectorized Computing**
   - `ndarray` creation, `dtype`, `shape`, reshaping, indexing, slicing, boolean masks
   - **Vectorization & Broadcasting:** Why NumPy runs 50–100× faster than Python `for` loops
   - **Core ML Math in Code:** Vectors, matrices, dot products (`@`), norms, cosine similarity, mean/variance/std, random sampling (`np.random.default_rng`)
2. **Tabular Data Engineering with `Pandas` (and `Polars` Intro)**
   - `Series` & `DataFrame`, reading CSV/Parquet/JSON
   - Selecting (`.loc` / `.iloc`), filtering, handling missing data (`NaN`), duplicates, data types
   - Aggregations (`.groupby()`), merging/joining tables, datetime features, vectorized feature engineering
   - Intro to **`Polars`** for fast, memory-efficient lazy DataFrames on large datasets
3. **Data Visualization & Exploratory Data Analysis (EDA)**
   - `Matplotlib` & `Seaborn`: distributions (histograms, boxplots), scatter plots, correlation heatmaps, training/validation loss curves
   - Spotting outliers, class imbalance, skewed features, and target leakage visually

**By the end of Module 09, you will understand:**
How ML represents data as vectors/matrices/tables, how to compute linear algebra & statistics in NumPy, and how to turn raw messy tables into clean, model-ready features.

---

### Module 10: Classical Machine Learning (`scikit-learn`)
**Goal:** Master the complete end-to-end supervised and unsupervised ML workflow—with strict engineering discipline around evaluation and preventing data leakage.

**Topics & Sub-contents:**
1. **Core ML Workflow & Preventing Data Leakage**
   - Supervised (Regression, Classification) vs. Unsupervised (Clustering, Dimensionality Reduction)
   - Train / Validation / Test splits & stratified splitting
   - **Golden Rule:** Fit scalers/encoders/imputers **only on training data**, never on test data!
   - Bias-Variance tradeoff (Underfitting vs. Overfitting)
2. **Clean Preprocessing with `Pipeline` & `ColumnTransformer`**
   - Handling numerical (imputation + scaling) and categorical features (One-Hot / Ordinal encoding) inside leak-free `scikit-learn` Pipelines
3. **Core Algorithms (How They Think & When to Use Each)**
   - **Regression:** Linear Regression, Ridge/Lasso regularization
   - **Classification:** Logistic Regression, k-NN, Decision Trees, Random Forests, **Gradient Boosted Trees (`XGBoost` / `LightGBM`)**
   - **Unsupervised:** K-Means clustering, PCA (dimensionality reduction)
4. **Evaluation Metrics That Actually Matter**
   - Regression: MAE, MSE, RMSE, $R^2$
   - Classification: Confusion Matrix, Accuracy (and why it lies on imbalanced data!), Precision, Recall, F1-Score, ROC-AUC, PR-AUC
5. **Cross-Validation, Tuning & Model Persistence**
   - k-Fold & Stratified k-Fold cross-validation
   - Hyperparameter tuning (`GridSearchCV`, `RandomizedSearchCV`, intro to `Optuna`)
   - Feature importance, error analysis, and saving/loading pipelines (`joblib`)

**By the end of Module 10, you will understand:**
How to build, validate, tune, and diagnose classical ML models properly without data leakage—and when simple gradient-boosted trees beat deep learning on tabular data.

---

### >>> MILESTONE PROJECT 4: End-to-End Tabular ML System
*(Unlocked after Modules 09–10: Scientific Python & Classical Machine Learning)*

- **Goal:** Solve a real-world tabular prediction problem (e.g., customer churn, house pricing, or fraud detection) from raw CSV to saved model.
- **Core Features:** Reproducible EDA notebook/script, leak-free `ColumnTransformer` + `Pipeline`, baseline vs. tuned tree models compared via cross-validation, clear metric & error analysis report, saved model artifact, and a CLI prediction script tested with `pytest`.

---

### Stage 4: Deep Learning, Applied AI & Production MLOps

---

### Module 11: Deep Learning & PyTorch Engineering
**Goal:** Understand how neural networks learn from scratch and write clean, idiomatic PyTorch code—including fine-tuning pretrained models with Hugging Face.

**Topics & Sub-contents:**
1. **PyTorch Tensors & Hardware Acceleration**
   - Creating & reshaping tensors, NumPy interop, moving tensors & models to GPU (`cuda`) or Apple Silicon (`mps`)
2. **How Neural Networks Learn (Autograd & Backpropagation)**
   - Forward pass, loss functions (`MSELoss`, `CrossEntropyLoss`), activation functions (`ReLU`, `GELU`, `Sigmoid`, `Softmax`)
   - Automatic differentiation (`requires_grad=True`, `.backward()`), gradient descent & optimizers (`SGD`, `AdamW`)
3. **PyTorch Architecture & Data Pipelines**
   - Subclassing `nn.Module` (`__init__` + `forward`)
   - Custom `Dataset` (`__len__`, `__getitem__`) & `DataLoader` (batching, shuffling, workers)
4. **The Canonical Training & Evaluation Loop**
   - Training step: `optimizer.zero_grad()` -> `preds = model(x)` -> `loss.backward()` -> `optimizer.step()`
   - Validation step: `model.eval()` + `with torch.no_grad():`
   - Regularization & diagnostics: Dropout, Weight Decay, Learning Rate Schedulers, Early Stopping, gradient clipping, saving/loading `state_dict`
5. **Modern Deep Learning & Transfer Learning (Hugging Face)**
   - Intuition behind CNNs (vision), **Embeddings**, and the **Transformer** architecture (self-attention)
   - Loading, fine-tuning, and running inference with pretrained models via Hugging Face `transformers` & `datasets`

**By the end of Module 11, you will understand:**
How neural networks compute gradients and update weights, how to write bug-free PyTorch training loops, and how to leverage pretrained Transformer models instead of training from scratch.

---

### Module 12: Applied AI (LLMs, RAG, Agents), Evaluation & MLOps Deployment
**Goal:** Build reliable, evaluated LLM & ML applications and ship them as real, monitored production services.

**Topics & Sub-contents:**
1. **Working with LLM APIs & Structured Outputs**
   - Tokenization, context windows, temperature, system vs. user prompts
   - Calling LLM APIs asynchronously (`asyncio`), handling rate limits/retries/streaming
   - Enforcing reliable **Structured JSON Outputs** using **Pydantic** schemas
2. **Embeddings & RAG (Retrieval-Augmented Generation)**
   - Semantic embeddings & cosine similarity search
   - Building a RAG pipeline: document ingestion, chunking strategies, vector indexing/hybrid search, reranking, and grounded citations
3. **Tool Calling & Agentic Workflows**
   - Giving LLMs structured Python tools (function calling), ReAct-style loops, guardrails, max-step limits, and human-in-the-loop safety
4. **Systematic AI / ML Evaluation (Evals)**
   - Why "vibes" fail in production: building golden eval datasets (JSONL)
   - Retrieval metrics (Recall@k, MRR), deterministic checks, LLM-as-a-Judge, latency & token cost tracking
5. **Serving & MLOps Production Engineering**
   - Exposing ML models & AI pipelines as HTTP APIs with **`FastAPI`** + Pydantic request/response schemas
   - Packaging reproducible services with **Docker** (`Dockerfile` + `uv`)
   - Experiment tracking (`MLflow` / Weights & Biases), model/prompt versioning, structured logging, and monitoring drift/errors

**By the end of Module 12, you will understand:**
How to engineer grounded RAG systems and tool-using AI agents, measure their quality quantitatively with evals, and deploy ML/AI services cleanly via FastAPI and Docker.

---

### >>> MILESTONE PROJECT 5 (Capstone): Production AI / ML Service
*(Unlocked after Modules 11–12: Deep Learning, Applied AI, Evals & MLOps)*

- **Goal:** Ship a complete, documented, GitHub-ready AI or ML application end to end. Choose either track (or combine them):
  - **Track A (Applied AI / LLM Engineer):** A **Domain-Specific RAG & Tool-Calling Assistant** backed by hybrid retrieval, Pydantic structured outputs, `asyncio` API calls, an automated JSONL eval suite measuring accuracy/latency/cost, served via `FastAPI` + `Docker`.
  - **Track B (ML / Deep Learning Engineer):** A **Fine-Tuned PyTorch / Hugging Face Model Service** (e.g., text classifier or vision model) with reproducible training, experiment tracking, comprehensive test/eval metrics, served via `FastAPI` + `Docker`.

---

*Roadmap ready! Open any Module guide (`Module_01_Foundations.md` through `Module_04_Core_Data_Structures.md`) or ask for the next module whenever you're ready.*
