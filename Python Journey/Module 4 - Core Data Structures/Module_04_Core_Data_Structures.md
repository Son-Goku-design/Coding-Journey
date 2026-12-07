# Module 04: Core Data Structures, Strings, Stacks/Queues & Complexity Basics

Welcome to **Module 04** of your **AI & ML Engineer Python Journey**! In Modules 01–03, variables held one value at a time. Real ML & AI code processes **collections**—text corpora, 2D feature matrices, word-to-ID vocabularies, batch queues, and unique tag sets. Here you will master strings, Python's four core collections (**`list`**, **`tuple`**, **`dict`**, **`set`**), **LIFO/FIFO** access patterns, copying rules, and **Big-O lookup intuition**.

> **How to use this guide:**
> Pay close attention to *mutability*, *copying behavior* (`.copy()` vs. `copy.deepcopy()`), and *lookup speed* (`O(1)` vs. `O(n)`). Then practice with the 8 difficulty-graded assignments at the end!

---

## Table of Contents
1. [Topic 1: Strings in Depth & Text Preprocessing Basics](#topic-1-strings-in-depth--text-preprocessing-basics)
2. [Topic 2: Lists, 2D Matrices & Copying (`.copy()` vs. `copy.deepcopy()`)](#topic-2-lists-2d-matrices--copying-copy-vs-copydeepcopy)
3. [Topic 3: Tuples (Ordered, Immutable Records)](#topic-3-tuples-ordered-immutable-records)
4. [Topic 4: Dictionaries (Hash-Based Key–Value Mappings)](#topic-4-dictionaries-hash-based-keyvalue-mappings)
5. [Topic 5: Sets (Unique Items & Fast Membership)](#topic-5-sets-unique-items--fast-membership)
6. [Topic 6: Stacks (LIFO), Queues (FIFO) & Big-O Lookup Intuition](#topic-6-stacks-lifo-queues-fifo--big-o-lookup-intuition)
7. [Topic 7: Comprehensions (Pythonic Data Transformation)](#topic-7-comprehensions-pythonic-data-transformation)
8. [Module 04 Summary & Assignment Questions](#module-04-summary--assignment-questions)

---

## Topic 1: Strings in Depth & Text Preprocessing Basics

### 1. Simple Explanation & Real-World Analogy
Think of a string (`str`) as a **row of letter tiles glued onto a board**:
- Every tile has a numbered seat (**index**), starting at `0` from the left—or `-1` counting backward from the right!
- Because the tiles are **glued down (immutable)**, you cannot swap one tile in place (`word[0] = "B"` crashes!). Instead, string methods return a **brand-new string**.
- **AI / ML Connection:** Every NLP and LLM pipeline starts with **text preprocessing**—stripping messy whitespace, lowercasing, removing noise, and splitting text into **tokens** (words).

### 2. Syntax & How the Logic Works

#### A. Positive & Negative Indexing + Slicing (`[start:stop:step]`)
```text
Characters:    P    Y    T    H    O    N
Positive:      0    1    2    3    4    5
Negative:     -6   -5   -4   -3   -2   -1
```

| Expression (`s = "PYTHON"`) | Result | Meaning |
| :--- | :--- | :--- |
| `s[0]` / `s[-1]` | `"P"` / `"N"` | First character / Last character |
| `s[1:4]` | `"YTH"` | Index `1` up to (not including!) `4` |
| `s[:3]` / `s[3:]` | `"PYT"` / `"HON"` | Start to index `3` / Index `3` to end |
| `s[::2]` | `"PTO"` | Every 2nd character from start to end |
| `s[::-1]` | `"NOHTYP"` | Step `-1` reverses the entire string! |

#### B. Essential String Methods (All Return a **New** String or Value)
| Method | What It Does | Example -> Output |
| :--- | :--- | :--- |
| `.strip()` | Removes leading/trailing spaces (or given chars) | `"  hi  ".strip()` -> `"hi"` |
| `.lower()` / `.upper()` | Converts all letters to lowercase / uppercase | `"Py".lower()` -> `"py"` |
| `.split(sep)` | Cuts a string into a **list** of tokens | `"a,b,c".split(",")` -> `["a", "b", "c"]` |
| `sep.join(items)` | Glues a list of strings back into one string | `"-".join(["a", "b"])` -> `"a-b"` |
| `.replace(old, new)` | Replaces all occurrences of `old` with `new` | `"cat".replace("c", "b")` -> `"bat"` |
| `.find(sub)` | Returns first index of `sub`, or **`-1`** if missing | `"python".find("th")` -> `2` |
| `.startswith()` / `.endswith()` | Returns `True` / `False` | `"data.jsonl".endswith(".jsonl")` -> `True` |

### 3. Examples

#### Example 1 (Basic — Cleaning & Slicing File Names)
```python
raw = "   train_dataset.jsonl   "
clean = raw.strip()

print("Starts with 'train':", clean.startswith("train"))
print("Ends with '.jsonl':", clean.endswith(".jsonl"))
print("Stem without extension:", clean[:-6])
```
**Output:**
```text
Starts with 'train': True
Ends with '.jsonl': True
Stem without extension: train_dataset
```

#### Example 2 (Practical AI/ML Logic — Simple NLP Text Tokenizer)
```python
def tokenize_text(raw_text: str) -> list[str]:
    """Clean punctuation/casing and split raw text into word tokens."""
    cleaned = raw_text.strip().lower().replace(".", "").replace(",", "")
    return cleaned.split()

sample = "   AI, ML, and   Python are AWESOME.  "
tokens = tokenize_text(sample)
print("Tokens:", tokens)
print("Rejoined:", " ".join(tokens))
```
**Output:**
```text
Tokens: ['ai', 'ml', 'and', 'python', 'are', 'awesome']
Rejoined: ai ml and python are awesome
```

### 4. Common Beginner Mistakes
1. **Forgetting strings are immutable:**
   - *Wrong:* `text = "ml"; text.upper(); print(text)` -> still prints `"ml"`!
   - *Fix:* Reassign it: `text = text.upper()`.
2. **Trying to edit one character by index:**
   - *Wrong:* `word[0] = "J"` -> `TypeError`. Use slicing: `word = "J" + word[1:]`.
3. **Writing `tokens.join(" ")` backwards:**
   - The **separator** calls `.join(...)`: `" ".join(tokens)` ✅.

---

## Topic 2: Lists, 2D Matrices & Copying (`.copy()` vs. `copy.deepcopy()`)

### 1. Simple Explanation & Real-World Analogy
A **list (`list`)** is a **numbered shopping cart** written inside `[...]`:
- **Ordered & Mutable:** You can edit, add, remove, or reorder items directly inside the same list.
- **2D Matrices:** A list of lists (`[[1, 2], [3, 4]]`) is the pure-Python precursor to NumPy matrices and PyTorch tensors!

### 2. Syntax & How the Logic Works

#### A. Modifying, Adding, Removing, Searching & Sorting
| Action | Method / Syntax | Effect (In-Place vs. Returns New) |
| :--- | :--- | :--- |
| Add 1 item to end | `lst.append(x)` | Mutates in place (`O(1)` fast; returns `None`) |
| Insert at index `i` | `lst.insert(i, x)` | Shifts items right (`O(n)`); mutates in place |
| Add all items from another list | `lst.extend([a, b])` | Appends each item individually (unlike `append`!) |
| Remove & return by index | `lst.pop()` / `lst.pop(i)` | End `.pop()` is `O(1)`; `.pop(0)` is `O(n)` slow! |
| Remove first matching value | `lst.remove(x)` | Mutates in place (`ValueError` if missing) |
| Delete by index | `del lst[0]` | Deletes directly without returning |
| Search / Count | `x in lst`, `lst.index(x)`, `lst.count(x)` | Linear scan (`O(n)`) |
| Sort / Reverse | `lst.sort()`, `lst.reverse()` | **Mutates in place** (returns **`None`**!) |
| Safe Sorted Copy | `new_lst = sorted(lst)` | Leaves `lst` untouched; **returns a new sorted list** |

#### B. Aliasing (`b = a`) vs. Shallow Copy (`.copy()`) vs. Deep Copy (`copy.deepcopy()`)
Because variables are **sticky name tags**, copying mutable lists requires care:

| Technique | What It Copies | Safe for Flat Lists (`[1, 2]`)? | Safe for Nested Lists (`[[1, 2]]`)? | Speed / Memory |
| :--- | :--- | :---: | :---: | :--- |
| `b = a` *(Alias)* | Nothing! Same list in memory | No | No | Instant |
| `b = a.copy()` *(Shallow)* | Outer list only; **inner lists still shared** | **Yes** | **No!** | Fast & light |
| `b = copy.deepcopy(a)` *(Deep)* | Outer list **+ every nested object inside** | Yes | **Yes** | **Slower & heavier** |

> **Why You Shouldn't Use `copy.deepcopy()` Everywhere:**
> `deepcopy()` recursively walks every nested object and maintains an internal tracking table—making it **much slower**, **memory-heavy** on large datasets, and prone to failing on uncopyable objects (open files, sockets, threads). **Rule of thumb:** Use `.copy()` for flat lists/dicts; use `copy.deepcopy()` *only* when cloning nested mutable structures you intend to mutate independently!

### 3. Examples

#### Example 1 (Shallow vs. Deep Copy on a 2D Feature Matrix)
```python
import copy

matrix = [[1, 2], [3, 4]]
shallow = matrix.copy()
deep = copy.deepcopy(matrix)

shallow[0].append(99)   # Mutates the shared inner row -> changes 'matrix' too!
deep[1].append(88)      # Fully independent -> 'matrix' is unaffected

print("Original:", matrix)
print("Deep copy:", deep)
```
**Output:**
```text
Original: [[1, 2, 99], [3, 4]]
Deep copy: [[1, 2], [3, 4, 88]]
```

#### Example 2 (Practical Logic — Traversing a 2D Grid)
```python
# 2 samples x 3 numeric features (like a tiny ML dataset before NumPy!)
features = [
    [1.0, 2.5, 3.0],
    [4.0, 5.5, 6.0],
]

print("Sample 1, Feature 2:", features[1][2])   # 6.0

for row in features:
    row_mean = sum(row) / len(row)
    print(f"Row {row} -> mean = {row_mean:.2f}")
```
**Output:**
```text
Sample 1, Feature 2: 6.0
Row [1.0, 2.5, 3.0] -> mean = 2.17
Row [4.0, 5.5, 6.0] -> mean = 5.17
```

### 4. Common Beginner Mistakes
1. **Writing `nums = nums.sort()` or `nums = nums.append(5)`:**
   - `.sort()`, `.reverse()`, `.append()`, and `.remove()` return **`None`**, wiping out your variable! Call `nums.sort()` on its own line, or use `nums = sorted(nums)`.
2. **Using `.append([4, 5])` instead of `.extend([4, 5])`:**
   - `.append([4, 5])` nests the whole list as 1 element; `.extend([4, 5])` adds `4` and `5` separately.

---

## Topic 3: Tuples (Ordered, Immutable Collections)

### 1. Simple Explanation & Real-World Analogy
A **tuple (`tuple`)** is a **laminated ID card** written with `(...)`: ordered like a list, but **immutable**—once created, nothing inside can be added, deleted, or replaced.

**Why AI/ML engineers use tuples constantly:**
- **Tensor/image shapes:** `(28, 28, 3)` (height, width, channels) — fixed dimensions!
- **Paired records:** `(input_text, label)` or `(x, y)` coordinates.
- **Dictionary keys & set elements:** Lists cannot be dict keys (mutable), whereas tuples can!

### 2. Syntax & How the Logic Works
```python
image_shape = (224, 224, 3)    # Packing
height, width, channels = image_shape  # Unpacking

# Single-element tuple MUST include a trailing comma!
not_a_tuple = (42)             # int -> 42
is_a_tuple = (42,)             # tuple -> (42,)
```

### 3. Examples

#### Example 1 (Basic — Unpacking & Type Check)
```python
split_ratios = (0.7, 0.15, 0.15)
train_r, val_r, test_r = split_ratios

print(f"Train: {train_r}, Val: {val_r}, Test: {test_r}")
print("Single-item tuple type:", type((1,)))
```
**Output:**
```text
Train: 0.7, Val: 0.15, Test: 0.15
Single-item tuple type: <class 'tuple'>
```

#### Example 2 (Practical Logic — Unpacking `(sample, label)` Pairs)
```python
labeled_data = [
    ("free prize now", 1),
    ("project meeting at 3", 0),
    ("win cash fast", 1),
]

spam_count = 0
for text, label in labeled_data:
    if label == 1:
        spam_count += 1
        print(f"Spam detected: '{text}'")

print("Total spam:", spam_count)
```
**Output:**
```text
Spam detected: 'free prize now'
Spam detected: 'win cash fast'
Total spam: 2
```

### 4. Common Beginner Mistakes
1. **Forgetting the trailing comma in a 1-item tuple:** `("a")` is a `str`, NOT a `tuple`—write `("a",)`.
2. **Unpacking count mismatch:** `a, b = (1, 2, 3)` raises `ValueError: too many values to unpack`.

---

## Topic 4: Dictionaries (Hash-Based Key–Value Mappings)

### 1. Simple Explanation & Real-World Analogy
A **dictionary (`dict`)** is a **labeled locker room** `{key: value}`:
- Look up values by a **unique, immutable key** (string, int, tuple) instead of a numeric index.
- **Hash-Based `O(1)` Lookup:** Python hashes the key to jump *straight* to its slot in memory—looking up a word in a 100,000-word NLP vocabulary dictionary takes roughly the same tiny fraction of a microsecond as in a 10-word dictionary!

### 2. Syntax & How the Logic Works
```python
vocab = {"<UNK>": 0, "python": 1, "ai": 2}

print(vocab["ai"])              # 2 (raises KeyError if key is missing!)
print(vocab.get("rust", 0))     # 0 (safe fallback to <UNK> ID!)

vocab["ml"] = 3                 # Add new key-value pair
vocab["ai"] = 20                # Update existing value
removed = vocab.pop("ml")       # Remove key and return its value (3)
```

| Iteration | Yields |
| :--- | :--- |
| `for k in d:` (or `d.keys()`) | Each **key** |
| `for v in d.values():` | Each **value** |
| `for k, v in d.items():` | Each **`(key, value)` pair** unpacked cleanly |

### 3. Examples

#### Example 1 (Basic — Token Frequency Counter with `.get()`)
```python
tokens = ["ai", "ml", "ai", "python", "ai", "ml"]
freq = {}

for tok in tokens:
    freq[tok] = freq.get(tok, 0) + 1

for word, count in freq.items():
    print(f"{word}: {count}")
```
**Output:**
```text
ai: 3
ml: 2
python: 1
```

#### Example 2 (Practical AI/ML Logic — Nested Experiment Registry)
```python
experiments = {
    "run_01": {"model": "logreg", "accuracy": 0.84, "lr": 0.01},
    "run_02": {"model": "rf",     "accuracy": 0.91, "lr": None},
}

print("run_02 accuracy:", experiments["run_02"]["accuracy"])

for run_id, metrics in experiments.items():
    print(f"{run_id}: {metrics['model']} -> acc={metrics['accuracy']:.2f}")
```
**Output:**
```text
run_02 accuracy: 0.91
run_01: logreg -> acc=0.84
run_02: rf -> acc=0.91
```

### 4. Common Beginner Mistakes
1. **Using `d[key]` on an untrusted key:** Raises `KeyError`—use `d.get(key, default)` or `if key in d:`.
2. **Checking `value in d` instead of `key in d`:** `"logreg" in experiments` checks **keys only** (returns `False`). Use `in d.values()` for values.

---

## Topic 5: Sets (Unique Items & Fast Membership)

### 1. Simple Explanation & Real-World Analogy
A **set (`set`)** is a **VIP guest list**:
- **Strictly unique items** (duplicates are dropped automatically).
- **Unordered** (no indexing like `s[0]`).
- **Hash-based `O(1)` membership:** Checking `word in stop_words_set` is lightning-fast even on tens of thousands of words!

### 2. Syntax & How the Logic Works
```python
vocab_set = {"ai", "ml", "ai"}   # -> {"ai", "ml"}
empty_set = set()                # MUST use set()! {} creates an empty DICT!

vocab_set.add("data")
vocab_set.discard("missing")     # Safe remove (unlike .remove(), never crashes)
```

| Operation | Operator | Example (`a = {1, 2, 3}`, `b = {3, 4, 5}`) | Result |
| :--- | :---: | :--- | :--- |
| **Union** (all unique from both) | `\|` | `a \| b` | `{1, 2, 3, 4, 5}` |
| **Intersection** (only in BOTH) | `&` | `a & b` | `{3}` |
| **Difference** (in `a`, NOT in `b`) | `-` | `a - b` | `{1, 2}` |
| **Symmetric Difference** (in one, not both) | `^` | `a ^ b` | `{1, 2, 4, 5}` |

### 3. Examples

#### Example 1 (Basic — Instant Vocabulary Deduplication)
```python
tokens = ["the", "cat", "sat", "on", "the", "mat", "the"]
unique_vocab = set(tokens)

print("Total tokens:", len(tokens))
print("Unique words:", len(unique_vocab))
print("'cat' in vocab?", "cat" in unique_vocab)
```
**Output:**
```text
Total tokens: 7
Unique words: 5
'cat' in vocab? True
```

#### Example 2 (Practical AI/ML Logic — Detecting Train/Test Overlap)
```python
train_ids = {"u1", "u2", "u3", "u4"}
test_ids = {"u4", "u5", "u6"}

leaked = train_ids & test_ids    # Users accidentally appearing in BOTH splits!
print("Data leakage IDs:", leaked)
print("Clean test IDs:", test_ids - train_ids)
```
**Output:**
```text
Data leakage IDs: {'u4'}
Clean test IDs: {'u5', 'u6'}
```

### 4. Common Beginner Mistakes
1. **Writing `s = {}` expecting an empty set:** `{}` creates an empty **`dict`**! Always use `set()`.
2. **Indexing a set (`s[0]`) or putting a `list` inside a set (`{[1, 2]}`):** Both raise `TypeError`.

---

## Topic 6: Stacks (LIFO), Queues (FIFO) & Big-O Lookup Intuition

### 1. Simple Explanation & Real-World Analogy
Sometimes *how* items enter and leave matters just as much as storing them:
- **Stack — LIFO (Last In, First Out):** Like a **stack of cafeteria plates**—you add to the top and take off the top. Used in **Undo (`Ctrl+Z`)**, Browser Back history, Python's own function call stack, and Depth-First Search (DFS).
- **Queue — FIFO (First In, First Out):** Like a **coffee-shop line**—whoever arrives first gets served first. Used in **job/inference request queues**, streaming buffers, sliding windows, and Breadth-First Search (BFS).
- **Big-O Intuition (`O(1)` vs. `O(n)`):**
  - **`O(1)` (Constant Time):** Takes the same instant effort whether you have 10 items or 10,000,000 items (like jumping directly to a numbered seat or hashed locker).
  - **`O(n)` (Linear Time):** Work grows proportionally with size `n` (like scanning every item in a list from index `0` to the end, or shifting every remaining element left after removing index `0`!).

### 2. Syntax & How the Logic Works

#### A. Stack (LIFO) with `list` vs. Queue (FIFO) with `collections.deque`
```python
from collections import deque

# 1. LIFO Stack -> regular list is ALREADY fast at the right end!
stack = []
stack.append("step_1")          # Push onto top -> O(1)
stack.append("step_2")
top = stack.pop()               # Pop from top -> "step_2", O(1)

# 2. FIFO Queue -> use collections.deque (NEVER list.pop(0) on big lists!)
queue = deque()
queue.append("job_1")           # Join back of line -> O(1)
queue.append("job_2")
first = queue.popleft()         # Serve from front -> "job_1", O(1)!
```

#### B. Big-O Speed Cheat Sheet (Why Data Structure Choice Matters at Scale)
| Operation | `list` | `collections.deque` | `dict` / `set` |
| :--- | :---: | :---: | :---: |
| Add/remove at **right end** (`.append()` / `.pop()`) | **`O(1)`** | **`O(1)`** | — |
| Add/remove at **left end** (`.insert(0, x)` / `.pop(0)` vs `popleft()`) | **`O(n)` slow!** | **`O(1)` fast!** | — |
| Index by position (`x[i]`) | **`O(1)`** | `O(n)` middle | — |
| Membership check (`item in x`) / Key lookup | **`O(n)` slow!** | `O(n)` | **`O(1)` instant!** |

### 3. Examples

#### Example 1 (Basic — LIFO Undo Stack vs. FIFO Job Queue)
```python
from collections import deque

# LIFO: Undo history
history = []
history.append("Typed 'Hello'")
history.append("Added 'World'")
print("Undo:", history.pop())         # Last action undone first!

# FIFO: Inference request queue
requests = deque(["req_A", "req_B", "req_C"])
while requests:
    current = requests.popleft()      # First request served first!
    print("Serving:", current)
```
**Output:**
```text
Undo: Added 'World'
Serving: req_A
Serving: req_B
Serving: req_C
```

#### Example 2 (Practical AI/ML Logic — Rolling Window of Last 3 Losses with `deque(maxlen=3)`)
```python
from collections import deque

# deque(maxlen=3) automatically drops the oldest value (FIFO) once length > 3!
recent_losses = deque(maxlen=3)

for loss in [0.90, 0.72, 0.58, 0.45, 0.41]:
    recent_losses.append(loss)
    moving_avg = sum(recent_losses) / len(recent_losses)
    print(f"Window: {list(recent_losses)} -> moving avg = {moving_avg:.3f}")
```
**Output:**
```text
Window: [0.9] -> moving avg = 0.900
Window: [0.9, 0.72] -> moving avg = 0.810
Window: [0.9, 0.72, 0.58] -> moving avg = 0.733
Window: [0.72, 0.58, 0.45] -> moving avg = 0.583
Window: [0.58, 0.45, 0.41] -> moving avg = 0.480
```

### 4. Common Beginner Mistakes
1. **Using `list.pop(0)` inside a loop on large data:**
   - Removing index `0` shifts *every* remaining item left (`O(n)` per pop -> `O(n^2)` total!). Use `collections.deque` + `.popleft()`.
2. **Calling `.pop()` or `.popleft()` on an empty stack/queue:**
   - Raises `IndexError`. Always check `if stack:` / `while queue:` first!
3. **Doing `if word in huge_list:` inside a loop:**
   - Scanning a 50,000-word list 50,000 times does 2.5 billion checks! Convert to a `set` once (`huge_set = set(huge_list)`) for instant `O(1)` membership checks.

---

## Topic 7: Comprehensions (Pythonic Data Transformation)

### 1. Simple Explanation & Real-World Analogy
A **comprehension** is a **compact assembly line** that builds a new `list`, `dict`, or `set` in one clean expression—replacing the 4-line *"empty container -> `for` loop -> optional `if` -> add item"* boilerplate.

### 2. Syntax & How the Logic Works
```python
# Classic loop vs. List Comprehension:
even_squares = [n ** 2 for n in range(1, 7) if n % 2 == 0]  # [4, 16, 36]
```

| Type | Syntax Pattern | Example -> Result |
| :--- | :--- | :--- |
| **List** | `[expr for x in seq if cond]` | `[x * 2 for x in [1, 2, 3]]` -> `[2, 4, 6]` |
| **Dict** | `{k_expr: v_expr for x in seq}` | `{w: len(w) for w in ["ai", "cat"]}` -> `{"ai": 2, "cat": 3}` |
| **Set** | `{expr for x in seq}` | `{ch.lower() for ch in "AaBb"}` -> `{"a", "b"}` |

> **When NOT to Use a Comprehension:** If logic has multiple steps, complex nested branches, or side effects (`print()`), use a normal `for` loop—readability always wins!

### 3. Examples

#### Example 1 (Basic — Filtering & Cleaning Text)
```python
raw_labels = ["  cat ", "", "  DOG", "  ", "bird"]
clean_labels = [lbl.strip().lower() for lbl in raw_labels if lbl.strip()]
print(clean_labels)
```
**Output:**
```text
['cat', 'dog', 'bird']
```

#### Example 2 (Practical AI/ML Logic — Filtering Model Scores & Building a Vocab Map)
```python
scores = {"sample_1": 0.92, "sample_2": 0.41, "sample_3": 0.85}

# Keep only high-confidence predictions (>= 0.80)
high_conf = {k: v for k, v in scores.items() if v >= 0.80}

# Build unique starting characters of sample keys
prefixes = {k[0].upper() for k in scores}

print("High confidence:", high_conf)
print("Prefixes:", prefixes)
```
**Output:**
```text
High confidence: {'sample_1': 0.92, 'sample_3': 0.85}
Prefixes: {'S'}
```

### 4. Common Beginner Mistakes
1. **Using a list comprehension just to call `print()`:** `[print(x) for x in items]` builds a wasted `[None, ...]` list—use a regular `for` loop.
2. **`if` vs. `if/else` placement:** Filtering (`if` only) goes at the **end** (`[x for x in a if x > 0]`); conditional value (`if/else`) goes at the **front** (`[1 if x > 0 else 0 for x in a]`).

---

## Module 04 Summary & Assignment Questions

### Quick Guide: Choosing the Right Data Structure
| Structure | Syntax | Ordered? | Mutable? | Lookup (`in` / key) | Best Used For |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`str`** | `"abc"` | Yes | No | `O(n)` | Text, slicing, NLP preprocessing |
| **`list`** | `[1, 2]` | Yes | **Yes** | `O(n)` *(index `O(1)`)* | Dynamic arrays, **LIFO stacks**, 2D matrices |
| **`collections.deque`** | `deque([1, 2])` | Yes | **Yes** | `O(n)` *(ends `O(1)`)* | **FIFO queues**, rolling/sliding windows |
| **`tuple`** | `(1, 2)` | Yes | No | `O(n)` *(index `O(1)`)* | Fixed shapes/records, unpacking, dict keys |
| **`dict`** | `{"a": 1}` | Insertion | **Yes** | **`O(1)`** | Vocab maps, JSON records, fast lookups |
| **`set`** | `{1, 2}` / `set()` | **No** | **Yes** | **`O(1)`** | Deduplication, fast `in`, train/test overlap checks |

---

### Module 04 Assignment Questions (By Difficulty)

*(Create files like `Easy1.py`, `Medium1.py`, `LogicChallenge1.py` inside `Module 4 - Core Data Structures/`. Everything below uses only Modules 01–04 concepts!)*

#### Easy
1. **Easy 1 (Strings & NLP Text Cleaning):**
   Write a function `clean_and_tokenize(sentence: str) -> list[str]` that takes messy text like `"  Hello,   AI   World!  "`, strips outer spaces, lowercases it, removes `,`, `.`, and `!` using `.replace()`, and splits it into a list of tokens. Print the token list, first token, last token, and reversed token string (`" ".join(tokens)[::-1]`).
2. **Easy 2 (Lists, Shallow Copy vs. `copy.deepcopy()`):**
   Start with a 2D matrix `weights = [[1, 2], [3, 4]]`.
   - Create `shallow = weights.copy()` and `deep = copy.deepcopy(weights)`.
   - Modify `shallow[0][0] = 99` and `deep[1][1] = 88`.
   - Print `weights`, `shallow`, and `deep`, and add a short `# comment` explaining why `weights[0][0]` changed to `99` while `weights[1][1]` stayed `4`!
3. **Easy 3 (Tuples & Unpacking — Model Scoreboard):**
   Store at least 4 `(model_name, accuracy)` tuples in a list (e.g., `[("LogReg", 0.84), ("RandomForest", 0.91), ...]`). Loop with tuple unpacking (`for name, acc in results:`) to compute the average accuracy and print the **best-performing model's name and accuracy**.

#### Medium
4. **Medium 1 (Dictionaries — Word Frequency & Word-to-ID Vocabulary):**
   Ask the user for a sentence, clean & split it into words, and build:
   - `freq`: a dictionary counting each word using `.get(word, 0) + 1`,
   - `word_to_id`: a dictionary mapping each unique word to a sequential integer ID starting at `1` (reserving `"<UNK>": 0`).
   Print both dictionaries cleanly using `.items()`.
5. **Medium 2 (Sets & Set Math — Train/Test Leakage & Playlist Check):**
   Given two lists of user IDs (with intentional duplicates!), convert them to sets `train_users` and `test_users` and print:
   - Leaked users present in **both** splits (`&`),
   - Clean test users **only** in test (`-`),
   - All unique users combined (`|`),
   - Users in **one split or the other, not both** (`^`).
6. **Medium 3 (LIFO Stack + FIFO Queue with `collections.deque`):**
   - *(a) LIFO Bracket Checker:* Given a string of parentheses like `"((()))"` or `"(()"`, use a `list` as a stack (`append` on `"("`, `pop` on `")"`) to return `True` if balanced and `False` otherwise (handle popping from an empty stack cleanly!).
   - *(b) FIFO Rolling Loss Window:* Given `losses = [1.2, 0.95, 0.80, 0.62, 0.55, 0.49]`, use `collections.deque(maxlen=3)` to print the moving average of the last 3 losses at every step.

#### Logic Challenges
7. **Logic Challenge 1 (Comprehensions Data Pipeline):**
   Given raw numeric strings `raw_vals = [" 22 ", "", " -5", "30", "bad", " 14 "]` *(hint: `.lstrip("-").isdigit()` checks if a stripped string is an integer!)*:
   - Use a **list comprehension** to extract valid integers into `temps_c`.
   - Use a **list comprehension** to convert only non-negative temps (`>= 0`) to Fahrenheit `(c * 9 / 5) + 32`.
   - Use a **dict comprehension** mapping each temp `c` in `temps_c` to `"Cold"` (`< 15`), `"Mild"` (`15–25`), or `"Hot"` (`> 25`).
   - Use a **set comprehension** to collect all unique comfort labels generated.
8. **Logic Challenge 2 (2D Nested Lists + Dicts — Feature Matrix Column Normalizer):**
   Represent 3 samples × 3 numeric features as a 2D list: `data = [[10, 200, 5], [20, 400, 15], [30, 300, 10]]` paired with feature names `("age", "income", "years")`. Write functions to:
   - Compute and return a dictionary `{feature_name: (col_min, col_max, col_avg)}` for every **column** using nested loops.
   - Return a **new** 2D matrix (without mutating `data`!) where each value `x` is min-max normalized using its own column's `(x - col_min) / (col_max - col_min)`.
