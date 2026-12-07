# Module 03: Functions — Reusable Logic, Scope & Functional Tools

Welcome to **Module 03** of your **AI & ML Engineer Python Journey**! In Modules 01 and 02, all your code lived from top to bottom in one long script. Now you will package logic into **named, pure, reusable functions**—the exact building blocks of preprocessing helpers, evaluation metrics, and ML pipelines.

> **How to use this guide:**
> Read each topic's short notes, trace how data flows *into* and *out of* each function, and try the examples in your editor (`python3` or `uv run`). At the end, work through the difficulty-graded assignments plus the AI/ML bonus challenge!

---

## Table of Contents
1. [Topic 1: Why Functions Exist & Defining Functions](#topic-1-why-functions-exist--defining-functions)
2. [Topic 2: Parameters vs. Arguments](#topic-2-parameters-vs-arguments)
3. [Topic 3: `return` vs. `print()`](#topic-3-return-vs-print)
4. [Topic 4: Variable Scope (Where Variables Live)](#topic-4-variable-scope-where-variables-live)
5. [Topic 5: Writing Clean Functions & Type Hints Preview](#topic-5-writing-clean-functions--type-hints-preview)
6. [Topic 6: Flexible Arguments (`*args`, `**kwargs`), `lambda` & Intro to Recursion](#topic-6-flexible-arguments-args-kwargs-lambda--intro-to-recursion)
7. [Module 03 Summary & Assignment Questions](#module-03-summary--assignment-questions)

---

## Topic 1: Why Functions Exist & Defining Functions

### 1. Simple Explanation & Real-World Analogy
Imagine a coffee shop where, every time a customer orders a latte, you have to re-read a 10-step manual from scratch. Instead, baristas give that 10-step routine a single name: **"Make Latte."**

A **function** is a named mini-program inside your program:
- **DRY (Don't Repeat Yourself):** Write the logic once, run it as many times as you want.
- **Divide & Conquer:** Break a big, scary problem into small, easy-to-test pieces.

> **Key Mental Model:**
> - **Defining (`def`)** = Writing the recipe card and filing it in memory. **(Nothing inside runs yet!)**
> - **Calling (`func()`)** = Telling the chef, *"Go cook that recipe right now!"*

### 2. Syntax & How the Logic Works
```python
def say_welcome():          # 1. Header: 'def', snake_case name, (), and ':'
    print("Welcome back!")  # 2. Indented body (4 spaces)

print("Start")
say_welcome()               # 3. Function call -> jumps into say_welcome()
print("End")
```

**Execution Trace (Notice how Python jumps!):**

| Step | Line Executed | What Python Does | Screen Output |
| :--- | :--- | :--- | :--- |
| 1 | `def say_welcome():` | Saves the function in memory; **skips the body** for now | *(nothing)* |
| 2 | `print("Start")` | Runs normal top-level line | `Start` |
| 3 | `say_welcome()` | **Pauses** here and **jumps up** into `say_welcome` | *(nothing)* |
| 4 | `print("Welcome back!")` | Runs the function body | `Welcome back!` |
| 5 | *(End of function)* | **Jumps right back** to where `say_welcome()` was called | *(nothing)* |
| 6 | `print("End")` | Resumes on the next line | `End` |

### 3. Examples

#### Example 1 (Basic)
```python
def print_divider():
    print("--------------------")

print_divider()
print(" Daily Report ")
print_divider()
```
**Output:**
```text
--------------------
 Daily Report 
--------------------
```

#### Example 2 (Practical Logic — Loop Inside a Function)
```python
def countdown_from_three():
    for sec in range(3, 0, -1):
        print(f"Launching in {sec}...")
    print("Liftoff!")

countdown_from_three()
```
**Output:**
```text
Launching in 3...
Launching in 2...
Launching in 1...
Liftoff!
```

### 4. Common Beginner Mistakes
1. **Calling a function before defining it:**
   - *Wrong:* Calling `greet()` on line 1 when `def greet():` is on line 5 -> `NameError: name 'greet' is not defined`.
   - *Fix:* Always place `def` **above** the code that calls it.
2. **Forgetting parentheses `()` when calling:**
   - *Trap:* Writing `say_welcome` instead of `say_welcome()` does **not** run the function—it just refers to the function object silently!

---

## Topic 2: Parameters vs. Arguments

### 1. Simple Explanation & Real-World Analogy
A toaster that only toasts one exact slice forever isn't very useful—you want a slot where you can drop in *any* bread.
- **Parameter:** The placeholder variable name inside `def` (the **empty slot** on the toaster).
- **Argument:** The actual value you pass in when calling the function (the **slice of bread** you drop in).

### 2. Syntax & How the Logic Works
Python gives you three clean ways to wire arguments into parameters:

```python
# 'item', 'price', and 'tax_rate' are PARAMETERS.
# 'tax_rate=0.05' has a DEFAULT value if the caller omits it.
def show_total(item, price, tax_rate=0.05):
    total = price * (1 + tax_rate)
    print(f"{item}: ${total:.2f}")
```

| Call Style | Example Call | How Python Matches Values |
| :--- | :--- | :--- |
| **1. Positional** | `show_total("Book", 20, 0.10)` | Matched strictly **left-to-right** (`item="Book"`, `price=20`, `tax_rate=0.10`) |
| **2. Default Used** | `show_total("Book", 20)` | `tax_rate` wasn't passed, so Python uses default `0.05` |
| **3. Keyword** | `show_total(price=20, item="Book")` | Matched **by name**—order doesn't matter and code is self-explanatory! |

> **Two Ordering Rules Python Enforces:**
> 1. **In `def`:** Required parameters **must** come before default parameters (`def f(a, b=1):` ✅, `def f(a=1, b):` ❌ `SyntaxError`).
> 2. **In calls:** Positional arguments **must** come before keyword arguments (`show_total("Book", price=20)` ✅, `show_total(item="Book", 20)` ❌ `SyntaxError`).

### 3. Examples

#### Example 1 (Basic — Positional & Default)
```python
def greet_user(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet_user("Aarav")              # Uses default greeting="Hello"
greet_user("Maya", "Good morning")  # Overrides greeting
```
**Output:**
```text
Hello, Aarav!
Good morning, Maya!
```

#### Example 2 (Practical Logic — Keyword Arguments for Clarity)
```python
def print_shipping_label(recipient, city, express=False):
    speed = "EXPRESS (1-Day)" if express else "Standard (5-Day)"
    print(f"To: {recipient} | City: {city} | Speed: {speed}")

print_shipping_label("Gokul", "Berlin")
print_shipping_label(city="Munich", recipient="Sara", express=True)
```
**Output:**
```text
To: Gokul | City: Berlin | Speed: Standard (5-Day)
To: Sara | City: Munich | Speed: EXPRESS (1-Day)
```

### 4. Common Beginner Mistakes
1. **Passing the wrong number of required arguments:**
   - Calling `greet_user()` without `name` -> `TypeError: missing 1 required positional argument: 'name'`.
2. **Putting a default parameter before a required one:**
   - `def calc(discount=0.1, price):` -> `SyntaxError: parameter without a default follows parameter with a default`.

---

## Topic 3: `return` vs. `print()`

### 1. Simple Explanation & Real-World Analogy
This is the **#1 most important concept** in Module 03:
- **`print()`** is like a calculator **flashing the answer on its screen**, then immediately wiping its memory. You can *see* it, but your code **cannot use that number** in the next calculation!
- **`return`** is like an ATM **handing cash into your hand**. The caller receives the actual value and can save it in a variable, do math with it, or pass it into another function.

### 2. Syntax & How the Logic Works

#### A. `print()` vs. `return` Side by Side
```python
def add_printed(a, b):
    print(a + b)        # Shows 5 on screen, hands back None!

def add_returned(a, b):
    return a + b        # Silently hands the integer 5 back to the caller

x = add_printed(2, 3)   # Prints 5, then x becomes None!
y = add_returned(2, 3)  # Prints nothing yet; y becomes 5!
print("x is:", x)       # x is: None
print("y * 10 is:", y * 10)  # y * 10 is: 50
```

#### B. Three Key Rules of `return`
1. **Implicit `None`:** Every function without a `return` statement (or with a bare `return`) automatically returns `None`.
2. **Immediate Exit (Early Return):** The instant Python hits `return`, the function **stops immediately**—just like `break` stops a loop! Any lines below `return` in that block never run.
3. **Returning Multiple Values *(Tuple Unpacking Preview)*:** Separate values with commas (`return hours, minutes`), and unpack them on the caller side (`h, m = convert_minutes(135)`).

### 3. Examples

#### Example 1 (Early Return / Guard Clause)
```python
def safe_divide(a, b):
    if b == 0:
        return None     # Exit early! No 'else' needed below.
    return a / b

print(safe_divide(10, 2))
print(safe_divide(10, 0))
```
**Output:**
```text
5.0
None
```

#### Example 2 (Returning Multiple Values)
```python
def split_seconds(total_seconds):
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return minutes, seconds

mins, secs = split_seconds(145)
print(f"145s = {mins} min and {secs} sec")
```
**Output:**
```text
145s = 2 min and 25 sec
```

### 4. Common Beginner Mistakes
1. **Trying to do math with a function that used `print()` instead of `return`:**
   - `total = add_printed(2, 3) + 10` -> `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
2. **Putting `return` inside the first iteration of a loop by mistake:**
   - *Bug:*
     ```python
     def count_up_to(n):
         for i in range(1, n + 1):
             return i    # Exits the WHOLE function on i = 1!
     ```
   - *Fix:* Only `return` inside a loop when you *want* to stop early (like searching for a match); otherwise place `return` **after** the loop (un-indented).

---

## Topic 4: Variable Scope (Where Variables Live)

### 1. Simple Explanation & Real-World Analogy
Think of variables like whiteboards in an office building:
- **Local Scope (Private Meeting Room):** Variables created *inside* a function live on that room's private whiteboard. When the function finishes, the whiteboard is **erased completely**. Outside code cannot see inside!
- **Global Scope (Main Lobby Board):** Variables created at the top level (outside all functions) can be **read** from anywhere in the file.

### 2. Syntax & How the Logic Works (The LEGB Rule)
When you use a variable name inside a function, Python searches for it in **LEGB** order:

| Order | Scope | Where It Lives |
| :--- | :--- | :--- |
| **1. L — Local** | Inside the current function (`def`) | Checked **first** |
| **2. E — Enclosing** | Inside an outer function (if you nest a `def` inside another `def`) | Checked second |
| **3. G — Global** | Top level of your `.py` file | Checked third |
| **4. B — Built-in** | Python's built-in names (`print`, `len`, `int`, `range`) | Checked **last** |

```python
tax_rate = 0.10              # GLOBAL variable

def compute_tax(amount):
    tax = amount * tax_rate  # 'amount' & 'tax' are LOCAL; reads global 'tax_rate'
    return tax

print(compute_tax(200))      # 20.0
# print(tax)                 # NameError! 'tax' disappeared when compute_tax() ended.
```

> **Why Changing Globals Inside Functions Is Avoided:**
> If you assign `count = count + 1` inside a function when `count` is global, Python thinks `count` is a **brand-new local variable** and crashes with `UnboundLocalError`! While a `global count` keyword exists, modifying globals makes bugs hard to trace. **Best practice:** pass values in as parameters and `return` the updated value (`count = increment(count)`).

### 3. Examples

#### Example 1 (Local Variables Stay Isolated)
```python
score = 100                  # Global 'score'

def play_bonus_round():
    score = 50               # Creates a separate LOCAL 'score' (does NOT overwrite global!)
    print("Inside function:", score)

play_bonus_round()
print("Outside function:", score)
```
**Output:**
```text
Inside function: 50
Outside function: 100
```

#### Example 2 (Clean Alternative to Mutating Globals)
```python
def deposit(balance, amount):
    if amount > 0:
        balance += amount
    return balance

account_balance = 100
account_balance = deposit(account_balance, 45)
print(f"Updated balance: ${account_balance}")
```
**Output:**
```text
Updated balance: $145
```

### 4. Common Beginner Mistakes
1. **`UnboundLocalError` when updating a global variable inside a function:**
   - *Bug:* `total = 0` outside, then `total += 5` inside `def add():` -> `UnboundLocalError`.
   - *Fix:* Pass `total` into `add(total)` and `return total + 5`.
2. **Trying to print a function's local variable from outside the function:**
   - Remember: local variables vanish as soon as the function returns. Use `return` to send the value out!

---

## Topic 5: Writing Clean Functions & Type Hints Preview

### 1. Simple Explanation & Real-World Analogy
Good tools do **one specific job** well—a thermometer measures temperature; it doesn't also turn on the heater and text your landlord.
- **Single Responsibility Principle (SRP):** Give each function **one clear purpose** and a descriptive verb name (`calculate_bmi`, `is_prime`, `normalize_score`).
- **Docstrings (`"""..."""`):** A short triple-quoted note on the **very first line** inside `def` explaining *what* the function does, its inputs, and what it returns. Editors show your docstring automatically when you hover over the function name!
- **Type Hints Preview (AI/ML Engineering Habit):** Optional labels showing what types go in (`weight_kg: float`) and what type comes out (`-> float`). Python doesn't enforce them at runtime, but VS Code, `Pydantic`, `FastAPI`, and ML teams rely on them to catch type mismatches early!

### 2. Syntax & How the Logic Works
```python
def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate and return Body Mass Index (BMI) given weight (kg) and height (m)."""
    return weight_kg / (height_m ** 2)
```
- Notice how `calculate_bmi` **only calculates and returns** the number—it doesn't call `input()` or `print()`. Pure calculation functions are easy to reuse inside data pipelines and unit tests!

### 3. Examples

#### Example 1 (Boolean Helper Function — `is_...` Pattern)
```python
def is_even(number):
    """Return True if number is even, otherwise False."""
    return number % 2 == 0

for n in range(1, 6):
    if is_even(n):
        print(f"{n} is even")
```
**Output:**
```text
2 is even
4 is even
```

#### Example 2 (Small Focused Functions Working Together)
```python
def celsius_to_fahrenheit(celsius):
    """Convert Celsius temperature to Fahrenheit."""
    return (celsius * 9 / 5) + 32

def describe_weather(fahrenheit):
    """Return a short comfort label for a Fahrenheit temperature."""
    if fahrenheit < 50:
        return "Cold"
    elif fahrenheit <= 77:
        return "Comfortable"
    else:
        return "Hot"

temp_f = celsius_to_fahrenheit(22)
print(f"22°C is {temp_f:.1f}°F ({describe_weather(temp_f)})")
```
**Output:**
```text
22°C is 71.6°F (Comfortable)
```

### 4. Common Beginner Mistakes
1. **Writing `if condition: return True else: return False`:**
   - Since `number % 2 == 0` is *already* `True` or `False`, just write `return number % 2 == 0`!
2. **Stuffing `input()`, math, and `print()` into one giant function:**
   - Keep calculation functions pure (parameters in -> `return` out), and handle `input()` / `print()` at the outer caller level when practical.

---

## Topic 6: Flexible Arguments (`*args`, `**kwargs`), `lambda` & Intro to Recursion

### 1. Simple Explanation & Real-World Analogy
- **`*args` (Any Number of Positional Arguments):** Think of a shopping basket—whether a customer drops in 1 item or 8 items, `*args` gathers all of them so you can loop over them with `for`. *(You've already used a function like this: `print("a", "b", "c")` accepts any number of items!)*
- **`**kwargs` (Any Number of Keyword Arguments):** Gathers extra `name=value` pairs—heavily used in AI/ML libraries for flexible **hyperparameters** (`train_model(lr=0.001, epochs=10, batch_size=32)`).
- **`lambda` (One-Line Throwaway Function):** A tiny shortcut for a simple 1-expression calculation when writing a full `def` feels too heavy (especially handy as `key=` functions when sorting data in Module 04+).
- **Recursion (A Function Calling Itself):** Like Russian nesting dolls—each call shrinks the problem by one step until it hits a **base case** (the smallest doll that stops the recursion).

### 2. Syntax & How the Logic Works

```python
# 1. *args collects extra positional arguments
def sum_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

# 2. **kwargs collects extra keyword (key=value) arguments
def log_hyperparams(model_name, **hyperparams):
    print(f"Model: {model_name}")
    for key, value in hyperparams.items():   # Loops over each key=value pair passed in
        print(f"  {key}: {value}")

# 3. lambda: lambda <params>: <single_expression> (implicitly returns the result!)
double = lambda x: x * 2

# 4. Recursion: ALWAYS needs a base case (stop condition) + smaller recursive step!
def factorial(n: int) -> int:
    if n <= 1:                      # Base case -> stops calling itself!
        return 1
    return n * factorial(n - 1)     # Recursive step -> shrinks n toward 1
```

> **Note:** The `*` and `**` stars are the magic syntax—`args` and `kwargs` are just naming conventions (so `*numbers` or `**hyperparams` works the exact same way!). For recursion, if a problem is just counting cleanly (like `factorial`), a `for` loop is usually faster and safer in Python—recursion shines later on trees and nested JSON!

### 3. Examples

#### Example 1 (`*args` & `**kwargs` in Action)
```python
def sum_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

def log_hyperparams(model_name, **hyperparams):
    print(f"[{model_name}]")
    for param, val in hyperparams.items():
        print(f" - {param}: {val}")

print("Sum of 2 nums:", sum_all(10, 20))
print("Sum of 4 nums:", sum_all(1, 2, 3, 4))
log_hyperparams("LinearNet", lr=0.001, epochs=10, batch_size=32)
```
**Output:**
```text
Sum of 2 nums: 30
Sum of 4 nums: 10
[LinearNet]
 - lr: 0.001
 - epochs: 10
 - batch_size: 32
```

#### Example 2 (`lambda` & Tracing Recursion)
```python
# Quick one-line lambda expression
relu = lambda x: x if x > 0 else 0   # A real neural-network activation function!
print("ReLU(-3):", relu(-3), "| ReLU(5):", relu(5))

# Recursion trace for factorial(4): 4 * factorial(3) -> 4 * 3 * 2 * 1 = 24
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("4! =", factorial(4))
```
**Output:**
```text
ReLU(-3): 0 | ReLU(5): 5
4! = 24
```
*(Rule of thumb: if you plan to save a function into a variable name for reuse, prefer a normal `def`—save `lambda` for quick inline helpers later on!)*

### 4. Common Beginner Mistakes
1. **Trying to put loops, `if/elif` blocks, or `return` keywords inside a `lambda`:**
   - A `lambda` can **only** hold a single expression, and it returns that expression's result automatically (writing `lambda x: return x * 2` is a `SyntaxError`).
2. **Wrong parameter order when mixing normal params, `*args`, and `**kwargs`:**
   - Correct order in `def`: `(regular, default=1, *args, **kwargs)`.
3. **Forgetting the base case in a recursive function:**
   - Without a stopping condition, Python calls itself until it hits the safety limit (~1,000 calls) and crashes with `RecursionError: maximum recursion depth exceeded`.

---

## Module 03 Summary & Assignment Questions

### Quick Reference Cheat Sheet
| Concept | Syntax / Example | Key Rule to Remember |
| :--- | :--- | :--- |
| **Define & Call** | `def greet(): ...` -> `greet()` | `def` only stores the code; `()` actually runs it |
| **Default Params** | `def bill(amt, tip=0.15):` | Non-default params **must** come before default params |
| **`return` vs `print()`** | `return total` | `print()` shows text (`None` returned); `return` sends value back & exits immediately |
| **Multiple Returns** | `return mins, secs` | Caller unpacks with `m, s = func(...)` |
| **Scope (LEGB)** | Local -> Enclosing -> Global -> Built-in | Local variables vanish when the function finishes; avoid mutating globals |
| **Type Hints & Docs** | `def scale(x: float) -> float:` + `"""..."""` | Self-documenting ML interfaces; checked by editors & Pydantic later |
| **Flexible Args** | `def f(*args, **kwargs):` | `*args` loops over extra positional values; `**kwargs` captures extra `key=value` hyperparameters |
| **Recursion** | Base case + smaller self-call | Always include a base case to prevent `RecursionError` |

---

### Module 03 Assignment Questions (By Difficulty)

*(Create files like `Easy1.py`, `Medium1.py`, `LogicChallenge1.py` inside this folder and practice! All problems use only Modules 01–03 concepts—no lists or dictionaries needed yet.)*

#### Easy
1. **Easy 1 (`def`, Parameters & `return`):**
   Write a function `rectangle_area(width, height)` with a short docstring that **returns** (not prints!) the area. Ask the user for `width` and `height` (`float`), call your function, and print the returned area formatted to 2 decimal places (`:.2f`).
2. **Easy 2 (Default Parameters & Keyword Arguments):**
   Write a function `calculate_final_price(price, discount_percent=0, tax_percent=5)` that returns the final price after subtracting the discount and then applying tax. Call and print results for three cases:
   - *(a)* Only passing `price=100` (uses both defaults)
   - *(b)* Passing `price=100` and a `20%` discount positionally
   - *(c)* Calling with **keyword arguments** in custom order: `tax_percent=10, price=200, discount_percent=15`
3. **Easy 3 (Boolean Helper + Early Return):**
   Write a function `is_leap_year(year)` that returns `True` if `year` is a leap year and `False` otherwise *(Rule: divisible by `4`, **except** years divisible by `100` unless they are also divisible by `400`)*. Ask the user for a year and use your function in an `if/else` block to print a clear message.

#### Medium
4. **Medium 1 (Multiple Return Values + Loops):**
   Write a function `analyze_range(start, end)` that loops from `start` to `end` (inclusive) and **returns two values**: `even_count` and `odd_sum` (how many even numbers exist in that range, and the sum of all odd numbers in that range). Unpack both returned values into variables and print them.
5. **Medium 2 (Scope & Pure State Updates — Mini ATM Helper):**
   Start with `balance = 500.0` at the top level. Without using `global`, write two functions:
   - `deposit(current_balance, amount)` -> if `amount > 0`, returns the new balance; otherwise prints `"Invalid deposit"` and returns `current_balance` unchanged.
   - `withdraw(current_balance, amount)` -> if `0 < amount <= current_balance`, returns the new balance; otherwise prints `"Insufficient funds or invalid amount"` and returns `current_balance` unchanged.
   Run a short `while` menu (`1` Deposit, `2` Withdraw, `3` Exit) updating `balance = deposit(...)` / `balance = withdraw(...)` on each action.
6. **Medium 3 (`*args` & `**kwargs` Practice):**
   - *(a)* Write `multiply_all(*numbers)` that returns the product of any number of arguments passed in (if no numbers are passed, return `1`). Test it with 2 numbers, 4 numbers, and 0 numbers.
   - *(b)* Write `build_receipt_footer(store_name, **extras)` that prints the store name and loops through `extras.items()` to print any optional footer details (e.g., `cashier="Maya", member_points=120`).

#### Logic Challenges
7. **Logic Challenge 1 (Modular Decomposition — Prime Twin Finder):**
   Reuse your prime logic cleanly by splitting responsibilities into **two functions**:
   - `is_prime(n)` -> returns `True` if `n >= 2` is prime, `False` otherwise (use an early `return False` as soon as you find a divisor!).
   - `print_twin_primes(limit)` -> loops up to `limit` and calls `is_prime()` to print every **twin prime pair** `(p, p + 2)` where *both* `p` and `p + 2` are `<= limit` and prime (for `limit = 20`, it should find `(3, 5)`, `(5, 7)`, `(11, 13)`, `(17, 19)`).
8. **Logic Challenge 2 (Number Manipulation with Functions — Palindrome & Digit Sum):**
   Without converting numbers to strings (`str()`), write two mathematical helper functions using `while`, `// 10`, and `% 10`:
   - `reverse_number(n)` -> reverses the digits of a positive integer `n` (e.g., `1234` -> `4321`).
   - `is_palindrome_number(n)` -> calls `reverse_number(n)` to return `True` if `n` reads the same backward and forward (e.g., `1221` -> `True`, `1234` -> `False`).
   Ask the user for a positive integer and print its reversed number and whether it is a palindrome!

#### AI / ML Bonus
9. **AI / ML Bonus (Typed Metric & Hyperparameter Helpers):**
   Write three small, type-hinted functions with docstrings:
   - `predict_linear(x: float, weight: float = 2.0, bias: float = 0.5) -> float` -> returns `weight * x + bias`.
   - `squared_error(y_true: float, y_pred: float) -> float` -> returns `(y_true - y_pred) ** 2`.
   - `print_run_config(experiment_name: str, **hyperparams)` -> prints the experiment name and each `key = value` hyperparameter passed in.
   Call all three together to evaluate a prediction for `x = 3.0` against `y_true = 7.0` and log your run config!
