# Module 02: Control Flow — Making Decisions & Repeating Actions

Welcome to **Module 02** of your **AI & ML Engineer Python Journey**! In Module 01, every script ran straight top-to-bottom. Here, you give your programs a **steering wheel** (`if` / `elif` / `else`) and an **engine for repetition** (`while` and `for`)—the exact building blocks behind model decision thresholds, data filtering, and training loops.

> **How to use this guide:**
> Read each topic slowly, trace the dry-run tables on paper, and run the examples in your editor (`python3` or `uv run`). At the end, practice with the combined exercises plus the AI/ML Bonus challenge!

---

## Table of Contents
1. [Topic 1: Boolean Logic & Truthiness](#topic-1-boolean-logic--truthiness)
2. [Topic 2: Conditional Statements (`if`, `elif`, `else`)](#topic-2-conditional-statements-if-elif-else)
3. [Topic 3: `while` Loops (Condition-Controlled Repetition)](#topic-3-while-loops-condition-controlled-repetition)
4. [Topic 4: `for` Loops & `range()` (Count-Controlled & Sequence Repetition)](#topic-4-for-loops--range-count-controlled--sequence-repetition)
5. [Topic 5: Loop Control & Nested Loops](#topic-5-loop-control--nested-loops)
6. [Module 02 Summary & Quick Practice (To Do Together)](#module-02-summary--quick-practice-to-do-together)

---

## Topic 1: Boolean Logic & Truthiness

### 1. Simple Explanation & Real-World Analogy
In Module 01, you learned that comparisons like `age >= 18` evaluate to `True` or `False`. Control flow relies on those `True` / `False` answers like a **bouncer at a door** or an **automatic sensor**:
- *"Is the door unlocked?"* -> Yes (`True`) or No (`False`).

In Python, however, conditions don't always have to be written with `==` or `>`. Python can also judge **any value** as either:
- **Truthy** (acts like `True` — *"there is something here"*), or
- **Falsy** (acts like `False` — *"this is zero, empty, or nothing"*).

Think of checking a tip jar: if the jar is completely empty (`0` coins) or missing (`None`), it's **Falsy**. If there is *anything* inside—even 1 penny or a note—it's **Truthy**.

Python also uses **short-circuit evaluation** with `and` and `or`. Like a smart reader who stops scanning a sentence the instant the final answer is guaranteed, Python stops evaluating left-to-right as soon as it already knows the outcome!

### 2. Syntax & How the Logic Works

#### A. Truthy vs. Falsy Values
Every value in Python has an inherent boolean meaning (what `bool(value)` returns):

| Category | **Falsy** (treated as `False`) | **Truthy** (treated as `True`) |
| :--- | :--- | :--- |
| **Booleans** | `False` | `True` |
| **Numbers** | `0`, `0.0` | Any non-zero number (`1`, `-5`, `0.001`) |
| **Strings** | `""` (empty string) | Any non-empty string (`"hi"`, `"0"`, `"False"`, `" "`) |
| **Nothingness** | `None` | — |
| **Collections** *(Module 04 preview)* | Empty: `[]`, `()`, `{}`, `set()` | Non-empty: `[1]`, `{"a": 1}` |

#### B. How Short-Circuit Evaluation Works (`and` / `or`)
Python evaluates `and` and `or` strictly **from left to right** and stops early whenever possible:
- **`A and B`:**
  1. Evaluate `A`.
  2. If `A` is **Falsy**, the whole `and` can never succeed — Python **stops immediately** (never even looks at `B`!) and returns `A`.
  3. If `A` is **Truthy**, Python evaluates `B` and returns `B`.
- **`A or B`:**
  1. Evaluate `A`.
  2. If `A` is **Truthy**, the whole `or` already succeeded — Python **stops immediately** (never even looks at `B`!) and returns `A`.
  3. If `A` is **Falsy**, Python evaluates `B` and returns `B`.

**Trace these expressions step by step:**

| Expression | Step 1 (Evaluate Left) | Does Python Evaluate Right? | Returned Value |
| :--- | :--- | :--- | :--- |
| `"" or "Guest"` | `""` is Falsy | **Yes** -> evaluates `"Guest"` | `"Guest"` |
| `"Maya" or "Guest"` | `"Maya"` is Truthy | **No** (short-circuits!) | `"Maya"` |
| `0 and 100` | `0` is Falsy | **No** (short-circuits!) | `0` |
| `5 and 100` | `5` is Truthy | **Yes** -> evaluates `100` | `100` |

> **Why short-circuiting matters:** Notice that `and` and `or` actually return **one of the operand values**, not always `True` or `False`! That enables clean fallback defaults like `name = user_input or "Guest"` and prevents crashes when guarding unsafe operations.

### 3. Progressive Examples

#### Example 1 (Basic)
```python
# Using truthiness and 'or' to provide a clean default fallback
entered_name = ""
display_name = entered_name or "Guest"

print("Is entered_name truthy?", bool(entered_name))
print("Welcome,", display_name)
```
**Output:**
```text
Is entered_name truthy? False
Welcome, Guest
```

#### Example 2 (Practical Logic)
```python
# Guarding division against zero using short-circuit evaluation with 'and'

total_points = 120
games_played = int(input("How many games did you play? "))

# Left side checks if games_played > 0.
# If the user types 0, the left side is False -> Python STOPS right there!
# It NEVER runs (120 / 0), preventing a ZeroDivisionError crash.
qualified = games_played > 0 and (total_points / games_played) >= 25

print(f"Qualified for MVP bonus (avg >= 25): {qualified}")
```
**Sample Run (when user enters `0`):**
```text
How many games did you play? 0
Qualified for MVP bonus (avg >= 25): False
```
*(If the user enters `4`, `4 > 0` is `True`, so Python continues to the right side: `120 / 4` = `30.0 >= 25` -> `True`.)*

### 4. Common Beginner Mistakes
1. **Thinking `"False"`, `"0"`, or `" "` (a space) is Falsy:**
   - *Trap:* `bool("False")` and `bool(" ")` are both **`True`**! Only the completely empty string `""` (zero characters) is Falsy.
2. **Writing `choice == "yes" or "y"`:**
   - *Bug:* Python parses this as `(choice == "yes") or ("y")`. Even if `choice` is `"no"`, `"no" == "yes"` is `False`, and `False or "y"` evaluates to `"y"`, which is **Truthy**—so it always acts like `"yes"`!
   - *Fix:* Repeat the comparison on both sides: `choice == "yes" or choice == "y"`.
3. **Forgetting `or` returns the value itself, not strictly `True`/`False`:**
   - `"Alex" or "Guest"` returns `"Alex"` (not `True`). Use `bool(...)` if you explicitly want a `bool`.

---

## Topic 2: Conditional Statements (`if`, `elif`, `else`)

### 1. Simple Explanation & Real-World Analogy
Imagine driving down a road and reaching a **fork with street signs**:
- **`if`:** *"If the sign says Left, take the left road."*
- **`elif` ("else if"):** *"Otherwise, if the sign says Straight, go straight."*
- **`else`:** *"Otherwise (if none of the signs matched), take the fallback road."*

Once you choose **one** branch and drive through it, you do **not** magically teleport back to drive down the other branches too—you continue down the main road past the fork.

To tell Python which lines belong *inside* a branch, Python uses **indentation** (leading spaces—usually **4 spaces**). Think of indentation as drawing a box around the lines that belong under that `if`, `elif`, or `else` header.

### 2. Syntax & How the Logic Works

#### A. The Three Conditional Shapes
```python
# 1. Single branch (if)
if is_raining:
    print("Take an umbrella.")

# 2. Two branches (if / else)
if age >= 18:
    print("Adult ticket")
else:
    print("Youth ticket")

# 3. Multi-branch (if / elif / else)
temperature = 28

if temperature >= 30:
    print("It's hot! Drink plenty of water.")
elif temperature >= 20:
    print("Warm and pleasant weather.")
elif temperature >= 10:
    print("A bit chilly — bring a light jacket.")
else:
    print("It's cold! Wear a heavy coat.")

print("Weather check complete.")
```

**Line-by-line dry run (with `temperature = 28`):**
1. **`temperature >= 30` (`28 >= 30`):** `False` -> skips `"It's hot!..."`.
2. **`temperature >= 20` (`28 >= 20`):** `True` -> runs `print("Warm and pleasant weather.")`.
3. **Remaining `elif` and `else`:** **Completely skipped!** Even though `28 >= 10` is also `True`, Python exits the entire `if/elif/else` chain as soon as the **first** match finishes.
4. **`print("Weather check complete.")`:** Not indented -> outside the conditional block -> always runs!

#### B. `if / elif / else` vs. Separate `if` Statements
- **Use `if / elif / else`** when the outcomes are **mutually exclusive** (only ONE choice should happen, like assigning a single letter grade `A`, `B`, `C`, `D`, or `F`).
- **Use separate `if` statements** when **multiple outcomes can happen at once** (like checking pizza toppings: `if extra_cheese:` AND `if mushrooms:` can both run!).

#### C. Why Order of `elif` Conditions Matters
Because Python picks the **first** `True` branch from top to bottom, always put the **strictest / narrowest condition first**:
```python
# BUGGY ORDER:
score = 95
if score >= 60:
    grade = "D"    # 95 >= 60 is True! Python stops here and assigns "D"!
elif score >= 90:
    grade = "A"    # Never reached for any score >= 60!

# CORRECT ORDER (highest threshold first):
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
```

#### D. Nested Conditionals vs. Flattening
Putting an `if` inside another `if` (nested) works, but deep nesting becomes hard to read. Often you can **flatten** nested logic using `elif` or `and`:

```python
# Nested (2 levels deep)
if has_ticket:
    if age >= 18:
        print("Welcome!")
    else:
        print("18+ only.")
else:
    print("Ticket required.")

# Flattened (cleaner, 1 level deep, reads top-to-bottom like a checklist!)
if not has_ticket:
    print("Ticket required.")
elif age < 18:
    print("18+ only.")
else:
    print("Welcome!")
```

> **AI / ML Connection — Threshold Classification:**
> Classification models output continuous probabilities like `0.87` or `0.42`. Ordered `if / elif / else` thresholds convert those scores into decisions (e.g., `>= 0.80` -> `"Spam"`, `>= 0.40` -> `"Needs Review"`, `else` -> `"Safe"`).

### 3. Progressive Examples

#### Example 1 (Basic)
```python
number = int(input("Enter an integer: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
```
**Sample Run:**
```text
Enter an integer: -7
Negative number
```

#### Example 2 (Practical Logic)
```python
# Online Store Shipping Calculator

order_total = float(input("Enter order total ($): "))
is_member = input("Are you a Plus member? (yes/no): ") == "yes"

# Rule 1: Orders of $50+ or Plus members get free shipping
# Rule 2: Orders of $25–$49.99 pay $4.99 shipping
# Rule 3: Orders under $25 pay $7.99 shipping
if order_total >= 50 or is_member:
    shipping = 0.00
    tier = "Free Shipping"
elif order_total >= 25:
    shipping = 4.99
    tier = "Standard Discounted Shipping"
else:
    shipping = 7.99
    tier = "Standard Shipping"

final_total = order_total + shipping
print(f"Shipping ({tier}): ${shipping:.2f}")
print(f"Final total: ${final_total:.2f}")
```
**Sample Run:**
```text
Enter order total ($): 32.00
Are you a Plus member? (yes/no): no
Shipping (Standard Discounted Shipping): $4.99
Final total: $36.99
```

### 4. Common Beginner Mistakes
1. **Forgetting the colon `:` after `if`, `elif`, or `else`:**
   - *Wrong:* `if age >= 18` -> `SyntaxError: expected ':'`
   - *Fix:* Every header line (`if ...:`, `elif ...:`, `else:`) must end with `:`.
2. **Inconsistent indentation (`IndentationError`) or accidental unindentation:**
   - All lines inside the same block must share the exact same indentation (standard: **4 spaces**).
   - If you forget to indent a line you wanted inside the `if`, Python runs it *every time*, even when the condition is `False`!
3. **Writing a condition after `else`:**
   - *Wrong:* `else age < 18:` -> `SyntaxError`
   - *Fix:* `else:` takes **no** condition (it catches everything else). If you want another condition, use `elif`.
4. **Using `=` instead of `==` inside `if`:**
   - *Wrong:* `if status = "ok":` -> `SyntaxError`
   - *Fix:* `if status == "ok":`.

---

## Topic 3: `while` Loops (Condition-Controlled Repetition)

### 1. Simple Explanation & Real-World Analogy
An `if` checks a question **once** and keeps moving forward. A `while` loop is like *"Keep stirring the soup **while** it is still cold"*—after every stir, you check the temperature again, and if it's still cold, you stir again!

Use a `while` loop when **you don't know ahead of time how many repetitions it will take**—for example, waiting until a user enters valid input, or keeping a menu open until the user types `"quit"`.

### 2. Syntax & How the Logic Works
Every healthy counter-based `while` loop has three parts: **1) Initialize**, **2) Test condition**, **3) Update**.

```python
count = 1               # 1. Initialize BEFORE the loop

while count <= 3:       # 2. Check condition BEFORE every iteration
    print(f"Lap {count}")
    count += 1          # 3. Update variable so the condition eventually becomes False!

print("Workout complete!")
```

**Iteration-by-iteration dry run:**

| Pass | Condition Check (`count <= 3`) | Output | `count` After Body |
| :--- | :--- | :--- | :--- |
| Start | — | — | `1` |
| 1 | `1 <= 3` -> `True` | `Lap 1` | `2` |
| 2 | `2 <= 3` -> `True` | `Lap 2` | `3` |
| 3 | `3 <= 3` -> `True` | `Lap 3` | `4` |
| 4 | `4 <= 3` -> `False` -> **Stop!** | — | `4` |

After Pass 4 fails the condition, Python jumps down to `print("Workout complete!")`. Notice that if `count` started at `10`, `10 <= 3` would be `False` immediately and the loop body would run **0 times**.

#### Sentinel-Controlled Loops
A **sentinel** is a special stop value (like `"quit"`, `"done"`, or `-1`) that tells the loop when to finish. To avoid crashing on the sentinel value, read the first input *before* the loop and read the next input at the *end* of the loop body.

> **AI / ML Connection — Convergence Loops:**
> Optimization algorithms (like gradient descent) often use a `while` loop with a **dual stopping condition**: `while error > tolerance and step < max_steps:`. That stops as soon as the model is accurate enough *or* hits a safety cap so it never runs forever!

### 3. Progressive Examples

#### Example 1 (Basic)
```python
# Simple rocket countdown using while
timer = 3

while timer > 0:
    print(timer)
    timer -= 1

print("Liftoff!")
```
**Output:**
```text
3
2
1
Liftoff!
```

#### Example 2 (Practical Logic)
```python
# Sentinel-Controlled Grocery Total Calculator
# Keeps reading item prices until the user types "done".

total = 0.0
item_count = 0

# "Prime" the loop by getting the first input before the while check
entry = input("Enter item price (or 'done' to finish): ")

while entry != "done":
    price = float(entry)
    total += price
    item_count += 1
    # Update 'entry' at the end so the while condition tests the NEW input next
    entry = input("Enter next item price (or 'done' to finish): ")

print(f"Items scanned: {item_count}")
print(f"Total due: ${total:.2f}")
```
**Sample Run:**
```text
Enter item price (or 'done' to finish): 4.50
Enter next item price (or 'done' to finish): 12.00
Enter next item price (or 'done' to finish): done
Items scanned: 2
Total due: $16.50
```

### 4. Common Beginner Mistakes
1. **Creating an Infinite Loop (forgetting to update the condition variable):**
   - *Wrong:*
     ```python
     count = 1
     while count <= 5:
         print(count)
         # Forgot count += 1! 'count' stays 1 forever!
     ```
   - *Tip:* If your terminal gets stuck printing forever, press **`Ctrl + C`** to stop the program.
2. **Updating in the wrong direction:**
   - *Bug:* `count = 1` with `while count <= 5:` and `count -= 1` (`1, 0, -1, -2...` is always `<= 5` -> infinite loop!).
3. **Off-by-one errors (`<` vs `<=`):**
   - `count = 1` with `while count < 5:` prints `1, 2, 3, 4` (4 times, not 5!). Trace the boundary values (`1` and `5`) on paper to be sure.
4. **Using `if` instead of `while`:**
   - `if entry != "done":` only runs **once** and moves on instead of repeating.

---

## Topic 4: `for` Loops & `range()` (Count-Controlled & Sequence Repetition)

### 1. Simple Explanation & Real-World Analogy
A `for` loop is like walking down a **row of lockers** or a **numbered checklist**: *"For every item in this sequence, do this action once, then automatically move to the next item."*

Unlike a `while` loop—where *you* have to initialize, check, and update a counter by hand—a `for` loop handles stepping to the next item **automatically** and stops cleanly when the sequence ends.

### 2. Syntax & How the Logic Works

#### A. Looping Over a String (Characters One by One)
```python
for ch in "Code":
    print(ch)
```
Python creates the label `ch` and points it to `"C"` on pass 1, `"o"` on pass 2, `"d"` on pass 3, and `"e"` on pass 4, then stops.

#### B. Looping Over Numbers with `range()`
`range()` generates a sequence of integers on demand using three optional arguments:

| Call | Pattern | Generated Numbers | Logic Rule |
| :--- | :--- | :--- | :--- |
| `range(5)` | `range(stop)` | `0, 1, 2, 3, 4` | Starts at `0`; **stops BEFORE `5`** (5 numbers total) |
| `range(1, 6)` | `range(start, stop)` | `1, 2, 3, 4, 5` | Includes `start` (`1`), **excludes `stop` (`6`)** |
| `range(0, 10, 2)` | `range(start, stop, step)` | `0, 2, 4, 6, 8` | Jumps by `+2` each time, stops before `10` |
| `range(5, 0, -1)` | negative `step` | `5, 4, 3, 2, 1` | Counts backward by `-1`, stops before `0` |

> **Golden Rule of `range(start, stop)`:** **`start` is included, `stop` is ALWAYS excluded.**

#### C. Tracing an Accumulator Loop
```python
total = 0

for num in range(1, 5):
    total += num

print("Sum:", total)
```

| Iteration | `num` | Calculation (`total += num`) | `total` After Iteration |
| :--- | :--- | :--- | :--- |
| Before loop | — | — | `0` |
| 1 | `1` | `0 + 1` | `1` |
| 2 | `2` | `1 + 2` | `3` |
| 3 | `3` | `3 + 3` | `6` |
| 4 | `4` | `6 + 4` | `10` |
| End of `range(1, 5)` | (`5` is excluded) | Loop finishes | Prints `Sum: 10` |

### 3. Progressive Examples

#### Example 1 (Basic)
```python
# Print a 5x multiplication table from 1 to 5
for n in range(1, 6):
    print(f"5 x {n} = {5 * n}")
```
**Output:**
```text
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
```

#### Example 2 (Practical Logic)
```python
# Counting how many vowels appear in a user's phrase

phrase = input("Enter a word or sentence: ")
vowel_count = 0

for ch in phrase:
    # The 'in' operator checks if 'ch' is found anywhere inside "aeiouAEIOU"
    if ch in "aeiouAEIOU":
        vowel_count += 1

print(f"Found {vowel_count} vowel(s).")
```
**Sample Run:**
```text
Enter a word or sentence: Python Journey
Found 4 vowel(s).
```
*(In `"Python Journey"`, the vowels are `o`, `o`, `u`, `e` -> 4!)*

### 4. Common Beginner Mistakes
1. **Expecting `range(1, 5)` to include `5`:**
   - `range(1, 5)` gives `1, 2, 3, 4`. If you want `1` through `5`, write `range(1, 6)`.
2. **Trying to loop over a bare integer (`for i in 5:`):**
   - *Wrong:* `for i in 5:` -> `TypeError: 'int' object is not iterable`
   - *Fix:* Wrap the count in `range()`: `for i in range(5):`.
3. **Putting the accumulator reset (`total = 0`) *inside* the loop:**
   - *Bug:*
     ```python
     for n in range(1, 5):
         total = 0       # Resets total back to 0 every iteration!
         total += n
     ```
   - *Fix:* Always initialize accumulators (`total = 0`) **before** the loop starts.
4. **Forgetting `-1` step when counting down:**
   - `range(5, 0)` produces **nothing** (0 iterations) because the default step is `+1`, and you can't count *up* from `5` to `0`! You must write `range(5, 0, -1)`.

---

## Topic 5: Loop Control & Nested Loops

### 1. Simple Explanation & Real-World Analogy
Sometimes you don't want a loop to run blindly from start to finish:
- **`break` (Emergency Exit):** You're checking a stack of envelopes for a golden ticket. The instant you find it, you **stop checking the rest** and walk out of the loop immediately.
- **`continue` (Skip This One):** You're packing apples from a crate. When you spot a bruised apple, you **skip the rest of the packing steps for that apple** and jump straight back to the top of the loop to inspect the *next* apple.
- **`else` on a Loop (`nobreak`):** Think of loop `else` as meaning **"if the loop finished cleanly without ever hitting `break`"**. For example: *"Search every locker for the key; if found, `break`. `else:` (if you checked every single locker and never broke out) report `'Key missing'`."*
- **Nested Loops (A Loop Inside a Loop):** Think of an analog clock's **hour hand (outer loop)** and **minute hand (inner loop)**. For every **1 tick** of the outer loop, the inner loop runs **all the way through its entire cycle** before the outer loop advances by 1!

### 2. Syntax & How the Logic Works

#### A. `break` vs. `continue` Side by Side
```python
# With break: stops completely at 3
for n in range(1, 6):
    if n == 3:
        break
    print(n)
# Prints: 1, 2

# With continue: skips 3, keeps going
for n in range(1, 6):
    if n == 3:
        continue
    print(n)
# Prints: 1, 2, 4, 5
```

#### B. The `else` Clause on `for` / `while` Loops
```python
word = "python"
target = "z"

for ch in word:
    if ch == target:
        print(f"Found '{target}'!")
        break
else:
    # Runs ONLY because 'break' was NEVER triggered
    print(f"'{target}' is not in '{word}'.")
```
- If `target` were `"t"`, Python would print `Found 't'!`, hit `break`, and **skip** the `else` block.
- Because `target` is `"z"`, `break` never runs, the loop exhausts all characters, and the `else` block executes (`'z' is not in 'python'.`).
*(This works identically with `while ... else:`!)*

#### C. Nested Loops Execution Trace
```python
for row in range(1, 3):        # Outer loop: 1, then 2
    for col in range(1, 4):    # Inner loop: 1, 2, 3 for EACH row
        print(f"({row}, {col})")
```

| Step | Outer (`row`) | Inner (`col`) | Output | What Happens Next |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `1` | `1` | `(1, 1)` | Inner advances to `col = 2` |
| 2 | `1` | `2` | `(1, 2)` | Inner advances to `col = 3` |
| 3 | `1` | `3` | `(1, 3)` | Inner finishes -> Outer advances to `row = 2` |
| 4 | `2` | `1` | `(2, 1)` | Inner restarts at `col = 1`, advances to `2` |
| 5 | `2` | `2` | `(2, 2)` | Inner advances to `col = 3` |
| 6 | `2` | `3` | `(2, 3)` | Inner finishes -> Outer finishes! |

> **AI / ML Connection — Training Epochs, Batches & Early Stopping:**
> Every PyTorch training loop you write later is literally a nested loop with `break` and `continue`:
> - **Outer loop:** iterates over **epochs** (`for epoch in range(1, num_epochs + 1):`)
> - **Inner loop:** iterates over **mini-batches** inside each epoch (`for batch in range(1, num_batches + 1):`)
> - **`continue`:** skips corrupted or empty data samples cleanly
> - **`break`:** implements **early stopping** when validation loss stops improving!

### 3. Progressive Examples

#### Example 1 (Basic)
```python
# Sum positive numbers entered by the user:
# - Ignore negative numbers using 'continue'
# - Stop completely when the user enters 0 using 'break'

total = 0

while True:
    num = int(input("Enter a positive number (0 to finish): "))

    if num == 0:
        break          # Exit the 'while True' loop immediately

    if num < 0:
        print("Negative numbers are ignored. Try again.")
        continue       # Jump back to the top of the loop

    total += num

print(f"Final sum: {total}")
```
**Sample Run:**
```text
Enter a positive number (0 to finish): 10
Enter a positive number (0 to finish): -4
Negative numbers are ignored. Try again.
Enter a positive number (0 to finish): 5
Enter a positive number (0 to finish): 0
Final sum: 15
```

#### Example 2 (Practical Logic)
```python
# Print a 4-row right triangle of stars using nested loops
# Note: print("*", end=" ") keeps the cursor on the same line (adds a space instead of newline)

rows = 4

for row in range(1, rows + 1):
    # Inner loop runs 'row' times (1 time on row 1, 2 times on row 2, etc.)
    for col in range(row):
        print("*", end=" ")
    # Blank print() moves the cursor to a fresh line at the end of each row
    print()
```
**Output:**
```text
* 
* * 
* * * 
* * * * 
```

### 4. Common Beginner Mistakes
1. **Infinite loop caused by `continue` inside a `while` loop:**
   - *Bug:*
     ```python
     n = 0
     while n < 5:
         if n == 2:
             continue   # Skips n += 1 below! n stays 2 FOREVER!
         print(n)
         n += 1
     ```
   - *Fix:* Always update the `while` counter **before** `continue` (or use a `for` loop, which updates automatically!).
2. **Expecting `break` to exit ALL nested loops at once:**
   - `break` only exits the **innermost loop** directly surrounding it. The outer loop keeps running!
3. **Misreading loop `else`:**
   - Beginners often think `for ... else` means *"run `else` if the loop ran 0 times"* or *"run `else` at the end of every loop."* Remember: loop `else` means **"ran to completion with NO `break`."**
4. **Forgetting the outer `print()` in nested grid loops:**
   - Without `print()` after the inner loop, every row gets mashed together onto one single line.

---

## Module 02 Summary & Quick Practice (To Do Together)

### Quick Guide: `for` vs. `while`
| Situation | Best Loop | Why |
| :--- | :--- | :--- |
| Repeat an exact number of times (`10` times, `1` to `100`) | **`for`** with `range()` | Automatic counter, no risk of forgetting `+= 1` |
| Visit every character in a string | **`for`** | Clean, direct item-by-item iteration |
| Repeat until the user enters `"quit"` or valid input | **`while`** | Unknown number of repetitions; stops on a condition |
| Menu loop that runs until user picks Exit | **`while True:`** + **`break`** | Keeps running cleanly until an explicit exit choice |

---

### Combined Warm-Up Practice (5 Short Exercises)
*I kept this list deliberately short and combined across all of Module 02 so we don't repeat the huge homework dumps from Module 01. Pick any one below—or just tell me in chat **"Let's practice Module 02 together!"**—and we'll work through them interactively step by step.*

1. **Easy (Conditionals & Order):** Ask the user for an age (`int`) and print `"Child"` (`< 13`), `"Teen"` (`13–17`), `"Adult"` (`18–64`), or `"Senior"` (`65+`). Handle negative ages cleanly too!
2. **Easy (`for` + `range` + Accumulator):** Ask the user for a positive integer `n`, then use a `for` loop to calculate and print the sum of all **even** numbers from `1` to `n` (inclusive).
3. **Medium (`while ... else` + `break`):** Build a 3-attempt PIN checker (secret PIN = `"2468"`). If the user gets it right, print `"Unlocked!"` and `break`. If they use all 3 attempts without succeeding, let the `else` block print `"Account locked."`
4. **Medium (Truthiness + `continue` + Sentinel):** Keep asking the user to type words to count how many valid words they entered. If they just press Enter (empty string `""`, Falsy!), print `"Empty input ignored"` and `continue`. If they type `"stop"`, `break` and print the total count.
5. **Logic Challenge (Nested Loops + Loop `else`):** Ask the user for a limit (e.g., `20`), and print every **prime number** from `2` up to that limit using a nested loop (`for num in range(2, limit + 1):` with an inner divisor loop using `break` and `else`).
6. **AI / ML Bonus (Simulated Training Loop with Early Stopping):** Start with `loss = 1.0`. Run a `for epoch in range(1, 21):` loop where each epoch multiplies `loss *= 0.8` and prints `f"Epoch {epoch}: loss = {loss:.4f}"`. If `loss < 0.15`, print `"Early stopping: target loss reached!"` and `break`. Attach a loop `else:` block that prints `"Max epochs reached without hitting target loss."`
