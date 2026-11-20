# Module 01: Foundations — How Python Thinks, Variables, Data Types & Operators

Welcome to **Module 01**! Before memorizing commands, your goal here is to build a mental model of **what Python is actually doing behind the scenes** every time it reads a line of your code.

> **How to use this guide:**
> Read each topic slowly, trace the dry runs by hand, and try running the examples on your computer. At the end of each topic, try the **Assignment Questions** without looking up answers—then share your code with me for review and feedback! (Note: Everything in this module can be solved using only what is taught in Module 01—no `if` statements or loops needed yet!)

---

## Table of Contents
1. [Topic 1: How Python Runs Code & Your First Program](#topic-1-how-python-runs-code--your-first-program)
2. [Topic 2: Variables & Memory Labels](#topic-2-variables--memory-labels)
3. [Topic 3: Core Primitive Data Types](#topic-3-core-primitive-data-types)
4. [Topic 4: Type Inspection & Type Conversion (Casting)](#topic-4-type-inspection--type-conversion-casting)
5. [Topic 5: User Input & Output Formatting](#topic-5-user-input--output-formatting)
6. [Topic 6: Operators & Order of Operations](#topic-6-operators--order-of-operations)

---

## Topic 1: How Python Runs Code & Your First Program

### 1. Simple Explanation & Real-World Analogy
Imagine writing a recipe for a very literal chef who follows instructions **strictly from top to bottom, one line at a time**, without guessing or skipping ahead. That is what a computer program is: a step-by-step recipe written in a language the computer understands.

Python itself has an **interpreter**—think of it as a translator sitting between you and the computer. You can talk to Python in two ways:
- **Interactive Mode (REPL — Read, Evaluate, Print, Loop):** Like having a quick back-and-forth conversation. You type one line, press Enter, and Python immediately replies. Great for testing tiny ideas.
- **Script Mode (`.py` files):** Like handing the chef a complete printed recipe card (`hello.py`) and saying, *"Cook this from line 1 to the end."*

Inside your code:
- **`print()`** is how your script speaks out loud to the screen.
- **Comments (`#`)** are sticky notes written in plain English for *humans* (including future-you). Python completely ignores everything after `#` on that line.

### 2. Syntax & How the Logic Works
```python
# This is a comment. Python skips this line completely.
print("Hello, world!")
print("Line 1", "Line 2")
```

**Step-by-step execution when you run a `.py` script:**
1. **Line 1:** Python sees `#` at the start. It treats the entire line as a comment and skips it. Nothing is executed.
2. **Line 2:** Python sees the function call `print(...)`.
   - First, it evaluates what is inside the parentheses: the text `"Hello, world!"`.
   - Next, `print` sends that text to your terminal/console screen and automatically moves the cursor to a new line.
3. **Line 3:** Python moves down to the next line.
   - It sees two pieces of text separated by a comma: `"Line 1"` and `"Line 2"`.
   - By default, `print()` joins comma-separated items with a single space (`" "`) and prints `Line 1 Line 2`, followed by a newline.
4. **End of file:** No more lines remain, so the program stops.

> **Important distinction:** In Interactive Mode (REPL), typing `2 + 3` shows `5` automatically. In a `.py` file, typing `2 + 3` calculates `5` silently and throws it away unless you wrap it in `print(2 + 3)`!

### 3. Progressive Examples

#### Example 1 (Basic)
```python
# Display a simple two-line greeting
print("Welcome to Python!")
print("Every line runs in order.")
```
**Output:**
```text
Welcome to Python!
Every line runs in order.
```

#### Example 2 (Practical Logic)
```python
# Printing a formatted receipt header for a small coffee shop

# Print a top border by repeating "=" or typing it directly
print("==============================")

# Pass multiple values separated by commas; print() adds a space between them
print("Item:", "Iced Coffee")
print("Price:", "$4.50")

# Calling print() with empty parentheses prints a blank line for spacing
print()

# Comments explain WHY we do something, not just what the code literally says
# Leave a polite footer at the bottom of the receipt
print("Thank you for visiting!")
print("==============================")
```
**Output:**
```text
==============================
Item: Iced Coffee
Price: $4.50

Thank you for visiting!
==============================
```

### 4. Common Beginner Mistakes
1. **Misspelling `print` or capitalizing it (`Print`):**
   - *Wrong:* `Print("Hi")` -> `NameError: name 'Print' is not defined`
   - *Why:* Python is case-sensitive. `print` and `Print` are completely different words to Python.
   - *Fix:* Always write `print(...)` in all lowercase.
2. **Forgetting quotes around text:**
   - *Wrong:* `print(Hello)` -> `NameError: name 'Hello' is not defined`
   - *Why:* Without quotes, Python thinks `Hello` is the name of a variable or command, not literal text.
   - *Fix:* Wrap text in quotes: `print("Hello")`.
3. **Forgetting the closing parenthesis or quote:**
   - *Wrong:* `print("Hello)` -> `SyntaxError: unterminated string literal`
   - *Fix:* Every opening `(` needs a closing `)`, and every opening `"` or `'` needs a matching closing quote.

### 5. Assignment Questions (Topic 1)
*(Solve these on your own and send me your code—do not look for solutions yet!)*

**Easy:**
1. Write a script that prints your name on the first line and your favorite hobby on the second line.
2. Print a single line containing three words (`"Learn"`, `"Code"`, `"Grow"`) by passing them as three separate comma-separated arguments inside a single `print()` call.
3. Add a comment at the top of a script explaining what the script does, print `"Step 1"`, print a blank line using `print()`, and then print `"Step 2"`.

**Medium:**
4. Print a 4-line text "business card" box made out of dashes (`-`) and pipes (`|`) displaying a fictional name and job title inside.
5. Write a script that prints the phrase `Python says: "Hello!"` (notice that the double quotes around `Hello!` must actually appear in the output!). *Hint: think about single quotes `'...'` vs double quotes `"..."`.*
6. Predict on paper what this code outputs **before** running it, then run it to verify and explain why in a comment:
   ```python
   # print("A")
   print("B") # print("C")
   print("D", "E")
   ```

**Logic Challenges:**
7. Using **only three `print()` statements**, draw a symmetrical 3-row pyramid made of `*` characters (1 star centered on row 1, 3 stars on row 2, 5 stars on row 3). Think carefully about spaces before the stars!
8. Write a tiny script that simulates a 3-step countdown (`3`, `2`, `1`, `Liftoff!`), using comments next to each line to document the exact execution order and what happens at the end of the file.

---

## Topic 2: Variables & Memory Labels

### 1. Simple Explanation & Real-World Analogy
Many tutorials describe a variable as a "box" that holds a value. That analogy breaks down later in Python, so let's learn the **accurate** mental model from Day 1:

Think of Python's memory as a huge warehouse. Values (like the number `25` or the word `"Maya"`) are objects sitting on shelves inside the warehouse. **A variable is a sticky name tag** attached to one of those objects.
- Writing `age = 25` creates the number `25` in memory and sticks the label `age` onto it.
- Writing `age = 26` does *not* erase `25` inside a box; it peels the `age` sticky note off `25` and sticks it onto a new number `26`!
- Writing `backup_age = age` puts a *second* sticky note named `backup_age` onto the *same* value that `age` is currently pointing to.

### 2. Syntax & How the Logic Works
```python
score = 10
bonus = 5
total = score + bonus
score = 20
```

**Critical rule of `=` (Assignment):**
In math, `=` means *"these two sides are equal."*
In Python, **`=` is an action**, not a statement of equality:
1. **First**, Python completely evaluates everything on the **right side** of `=`.
2. **Second**, Python attaches the name on the **left side** of `=` to that result.
(Equality checking in Python uses two equals signs: `==`, which we will cover in Topic 6.)

**Line-by-line dry run of the code above:**

| Line | Code | What Python Does | Memory State After Line |
| :--- | :--- | :--- | :--- |
| 1 | `score = 10` | Evaluates `10`; sticks label `score` onto `10` | `score -> 10` |
| 2 | `bonus = 5` | Evaluates `5`; sticks label `bonus` onto `5` | `score -> 10`, `bonus -> 5` |
| 3 | `total = score + bonus` | Looks up `score` (`10`), looks up `bonus` (`5`), computes `15`; sticks `total` onto `15` | `score -> 10`, `bonus -> 5`, `total -> 15` |
| 4 | `score = 20` | Moves label `score` to `20`. **Notice `total` does NOT change!** `total` still points to `15` because line 3 already finished running. | `score -> 20`, `bonus -> 5`, `total -> 15` |

**Variable Naming Rules:**
- **Allowed characters:** Letters (`a-z`, `A-Z`), digits (`0-9`), and underscores (`_`).
- **Cannot start with a digit:** `player1` is valid; `1player` is invalid.
- **No spaces or hyphens:** Use `user_name`, not `user name` or `user-name`.
- **Case-sensitive:** `name`, `Name`, and `NAME` are three separate labels.
- **No reserved keywords:** Cannot name a variable `if`, `else`, `for`, `while`, `True`, `False`, `None`, `class`, `def`, etc.
- **Avoid built-in names:** Never name a variable `print` or `type`, or you will cover up Python's built-in tool!
- **Style convention (`snake_case`):** Use lowercase words separated by underscores (`total_price`, `items_in_cart`).

### 3. Progressive Examples

#### Example 1 (Basic)
```python
name = "Aarav"
age = 19

print(name)
print(age)

# Reassigning 'age' moves the label to a new number
age = 20
print(age)
```
**Output:**
```text
Aarav
19
20
```

#### Example 2 (Practical Logic)
```python
# Tracking a player's score across rounds in a game

# Start the player at zero points
points = 0

# Player collects a coin worth 10 points.
# Python reads current 'points' (0), adds 10 -> 10, then re-attaches 'points' to 10.
points = points + 10
print("After coin:", points)

# Player defeats a boss for 50 points
points = points + 50
print("After boss:", points)

# Save a checkpoint copy before a risky trap
checkpoint = points

# Player hits a trap and loses 15 points
points = points - 15
print("Current points:", points)
print("Checkpoint remains:", checkpoint)  # Still 60!
```
**Output:**
```text
After coin: 10
After boss: 60
Current points: 45
Checkpoint remains: 60
```

### 4. Common Beginner Mistakes
1. **Putting the variable on the right side of `=`:**
   - *Wrong:* `10 = score` -> `SyntaxError: cannot assign to literal`
   - *Why:* The left side of `=` must always be the label (variable name), and the right side must be the value.
   - *Fix:* `score = 10`
2. **Expecting variables to work like spreadsheet formulas:**
   - *Trap:*
     ```python
     a = 5
     b = a * 2   # b is 10
     a = 100
     print(b)    # Still prints 10, NOT 200!
     ```
   - *Why:* `b = a * 2` calculates `10` *at that moment*. Changing `a` later does not automatically recalculate `b`.
   - *Fix:* If you want `b` updated after `a` changes, you must run `b = a * 2` again.
3. **Using a variable before creating it:**
   - *Wrong:*
     ```python
     print(city)
     city = "Tokyo"
     ```
     -> `NameError: name 'city' is not defined`
   - *Why:* Remember Python reads top to bottom! At line 1, the `city` label does not exist yet.
   - *Fix:* Always define variables *before* using them.

### 5. Assignment Questions (Topic 2)

**Easy:**
1. Create three variables: `first_name`, `country`, and `birth_year`. Print each of them on separate lines.
2. Create a variable `balance = 100`. On the next line, subtract `25` from `balance` and save the result back into `balance`. Print the final `balance`.
3. Fix the invalid variable names in this snippet so the code runs cleanly using `snake_case`:
   ```python
   2nd_player = "Liam"
   user-score = 50
   high score = 100
   ```

**Medium:**
4. Trace this code **on paper first** (write down what `x`, `y`, and `z` hold after every line), then run it to check your trace:
   ```python
   x = 4
   y = x + 3
   x = 10
   z = x + y
   y = z
   print(x, y, z)
   ```
5. Write a script that stores `item_price = 15` and `quantity = 4`, calculates `subtotal`, applies a `discount = 10`, stores the final value in `final_total`, and prints `final_total`.
6. Suppose `a = 5` and `b = 12`. Without typing the literal numbers `12` or `5` again, write code to **swap** their values so `a` becomes `12` and `b` becomes `5`. Print `a` and `b`. *(Hint: You can use a third temporary variable `temp`!)*

**Logic Challenges:**
7.Now try the **swap problem again (`a = 5`, `b = 12`)**, but this time **do NOT use a third variable** (`temp`) and do NOT use Python's shortcut `a, b = b, a`—solve it purely using arithmetic (`+` and `-`)! Trace each line to prove why it works.
8. A store starts with `stock = 50`. In the morning, it sells `12` units. At noon, a delivery doubles whatever stock is currently left. In the afternoon, `8` units are sold. Using only **one** variable named `stock` (no other variables), update `stock` step by step and print the remaining stock after each event.  

---

## Topic 3: Core Primitive Data Types

### 1. Simple Explanation & Real-World Analogy
In real life, `"42"` written on a jersey (just text/characters—you don't add two jersey numbers together) is completely different from `42` apples (a quantity you can do math with), or `42.5` kilometers (a fractional measurement), or "Yes/No" (a truth switch).

Python gives values different **data types** so it knows what rules and actions make sense for each value. The 5 fundamental types you will use everywhere are:
- **`int` (Integer):** Whole numbers with no decimal point (`-3`, `0`, `42`, `1000000`).
- **`float` (Floating-point number):** Numbers with a decimal point (`3.14`, `-0.5`, `10.0`).
- **`str` (String):** Any sequence of characters wrapped in quotes (`"hello"`, `'123'`, `""`). Think of characters "strung together" like beads on a string.
- **`bool` (Boolean):** A light switch with only two states: `True` or `False`.
- **`None` (`NoneType`):** An intentional placeholder meaning *"nothing / not set yet"*—like a blank form field rather than typing `0` or `"empty"`.

### 2. Syntax & How the Logic Works
```python
count = 7            # int
price = 19.99        # float
label = "7"          # str (digits inside quotes are TEXT, not a number!)
is_open = True       # bool (must start with capital T or F)
middle_name = None   # NoneType (must start with capital N, no quotes)
```

**How Python distinguishes them as it reads a line:**
1. Sees bare digits with no decimal point -> creates an **`int`** (`7`).
2. Sees digits with a decimal point `.` -> creates a **`float`** (`19.99`, and even `7.0` is a `float`, not an `int`).
3. Sees matching `'...'` or `"..."` -> creates a **`str`**, storing the exact characters inside, even if they look like numbers (`"7"`) or nothing at all (`""`, an empty string).
4. Sees exact capitalized keywords `True` or `False` (without quotes) -> creates a **`bool`**.
5. Sees exact capitalized keyword `None` (without quotes) -> points to the special **`None`** object.

> **Logic Note on Floats:** Computers store decimal numbers in binary (base 2), which means certain base-10 fractions like `0.1` cannot be represented with infinite exactness—just like `1/3` cannot be written finitely in base 10 (`0.3333...`). That's why `0.1 + 0.2` in Python gives `0.30000000000000004`! Keep that in mind whenever comparing decimals.

### 3. Progressive Examples

#### Example 1 (Basic)
```python
items = 3
weight_kg = 2.5
product = "Apples"
in_stock = True
coupon_code = None

print(items, weight_kg, product, in_stock, coupon_code)
```
**Output:**
```text
3 2.5 Apples True None
```

#### Example 2 (Practical Logic)
```python
# Modeling a user profile on a shopping app with appropriate data types

# User ID and age are whole counts -> int
user_id = 1042
age = 24

# Account balance can have cents -> float
wallet_balance = 50.00

# Text fields -> str
username = "maya_codes"
# Empty string "" means user has a bio field that is intentionally blank text
bio = ""

# Account status flag -> bool (yes/no decision)
is_verified = True

# Phone number hasn't been provided yet -> None (distinct from 0 or "none")
phone_number = None

print("User:", username, "| ID:", user_id)
print("Balance:", wallet_balance, "| Verified:", is_verified)
print("Phone:", phone_number)
```
**Output:**
```text
User: maya_codes | ID: 1042
Balance: 50.0 | Verified: True
Phone: None
```

### 4. Common Beginner Mistakes
1. **Writing `true`, `false`, or `none` in lowercase:**
   - *Wrong:* `is_ready = true` -> `NameError: name 'true' is not defined`
   - *Fix:* Capitalize the first letter: `True`, `False`, `None`.
2. **Putting quotes around booleans or `None`:**
   - *Wrong:* `is_admin = "False"` or `result = "None"`
   - *Why:* `"False"` is a **string** of 5 letters, not the boolean `False`! (Worse yet, later you'll learn `"False"` is treated as "truthy" because it isn't empty!)
   - *Fix:* Never put quotes around `True`, `False`, or `None`.
3. **Writing commas inside large numbers:**
   - *Wrong:* `population = 1,000,000`
   - *Why:* Commas have a special meaning in Python (they create a **tuple** of three numbers `(1, 0, 0)`, not one million!).
   - *Fix:* Write `1000000` or use underscores for readability: `1_000_000` (Python ignores underscores inside numbers!).

### 5. Assignment Questions (Topic 3)

**Easy:**
1. Create one variable for each of the 5 primitive types (`int`, `float`, `str`, `bool`, `None`), using descriptive `snake_case` names for a movie ticket booking. Print all five.
2. What is the difference between `0`, `0.0`, `"0"`, and `None`? Explain in comments inside a `.py` file.
3. Rewrite `distance = 149,600,000` cleanly in Python using underscore separators so it represents one hundred forty-nine million six hundred thousand as a single `int`, and print it.

**Medium:**
4. Look at these values and classify each one's exact data type (`int`, `float`, `str`, `bool`, or `NoneType`) **before** testing them:
   - `a = "True"`
   - `b = 4.0`
   - `c = -12`
   - `d = False`
   - `e = ""`
   - `f = None`
5. Write a script representing a product in an online store (`product_name`, `price`, `quantity_in_stock`, `is_on_sale`, `discount_code`). Set `discount_code` to represent "no code applied yet". Print a clear summary across multiple lines.
6. Test `print(0.1 + 0.2)` in Python, and write a short comment above it explaining why the output isn't strictly `0.3`.

**Logic Challenges:**
7. Why would a developer store a customer's **ZIP/postal code** (like `"02138"`) or **phone number** as a `str` instead of an `int`? Write your answer in comments and demonstrate with a small code example what happens if you store `02138` as an integer (hint: try `zip_code = 02138` vs `zip_code = 2138`).
8. Imagine designing a weather sensor variable `temperature_c`. Suppose the sensor fails to report a reading today. Explain in comments why setting `temperature_c = 0` is a dangerous logic bug compared to setting `temperature_c = None`.

---

## Topic 4: Type Inspection & Type Conversion (Casting)

### 1. Simple Explanation & Real-World Analogy
Suppose a delivery form has `"5"` written on paper (text) and `3` apples in a basket (number). If you ask someone to "add `"5"` and `3`", is the answer `"53"` (sticking symbols together) or `8` (counting total items)? A human has to guess—**Python refuses to guess** to protect you from silent bugs!

Instead, Python lets you:
1. **Inspect** what type a value currently is using `type()`.
2. **Convert (cast)** a value explicitly into another type using `int()`, `float()`, `str()`, or `bool()` so your intent is 100% clear.

### 2. Syntax & How the Logic Works
```python
raw_price = "12"
tax = 3

print(type(raw_price))      # <class 'str'>
numeric_price = int(raw_price)
total = numeric_price + tax
print(total)                # 15
```

**Why `"5" + "3"` is `"53"` while `5 + 3` is `8`:**
- When `+` sits between two **strings** (`"5" + "3"`), `+` means **concatenation** (gluing text end-to-end) -> `"53"`.
- When `+` sits between two **numbers** (`5 + 3`), `+` means **arithmetic addition** -> `8`.
- When `+` sits between a **string and a number** (`"5" + 3`), Python stops with a `TypeError` because the two sides belong to incompatible worlds!

**How each conversion function behaves:**
- **`int(x)`:** Converts a compatible string (`"42"`) or float (`3.9`) into an integer.
  - *Crucial logic detail:* `int(3.9)` **chops off (truncates)** the decimal part to become `3`—it does **not** round to `4`!
  - `int(True)` is `1`; `int(False)` is `0`.
- **`float(x)`:** Converts an integer (`5` -> `5.0`) or numeric string (`"3.14"` -> `3.14`) into a float.
- **`str(x)`:** Turns practically *any* value into text (`42` -> `"42"`, `True` -> `"True"`). Never fails for primitives.
- **`bool(x)`:** Converts a value based on whether it represents "something" vs "emptiness":
  - `0`, `0.0`, `""` (empty string), and `None` become **`False`**.
  - Everything else (`1`, `-5`, `0.001`, `"hello"`, `"False"`, `"0"`) becomes **`True`**!

### 3. Progressive Examples

#### Example 1 (Basic)
```python
text_num = "25"
print(type(text_num))        # <class 'str'>

actual_num = int(text_num)
print(type(actual_num))      # <class 'int'>
print(actual_num + 5)        # 30
```
**Output:**
```text
<class 'str'>
<class 'int'>
30
```

#### Example 2 (Practical Logic)
```python
# Combining text and calculated numbers cleanly using type conversion

item = "Notebook"
price_text = "4.50"    # Imagine this came from a text file or form
quantity = 3

# Convert price_text from str to float so we can multiply accurately
unit_price = float(price_text)

# float * int automatically produces a float
total_cost = unit_price * quantity

# Use str() if gluing a number into a message with '+'
message = "Total for " + str(quantity) + " " + item + "s: $" + str(total_cost)
print(message)
```
**Output:**
```text
Total for 3 Notebooks: $13.5
```
*(In Topic 5, you will learn **f-strings**, which make building messages like line 14 much cleaner!)*

### 4. Common Beginner Mistakes
1. **Trying to pass a decimal string directly to `int()`:**
   - *Wrong:* `int("3.99")` -> `ValueError: invalid literal for int() with base 10: '3.99'`
   - *Why:* `int()` only parses whole-number strings. It sees the `.` character and rejects it.
   - *Fix:* First convert to `float`, then to `int` if you really want a whole number: `int(float("3.99"))` -> `3`.
2. **Expecting `int()` to round numbers:**
   - *Wrong:* Assuming `int(9.9)` gives `10`. It gives `9`!
   - *Fix:* Remember `int()` truncates toward zero. (If you want rounding, Python has a built-in `round(9.9)` function.)
3. **Gluing a string and a number with `+`:**
   - *Wrong:* `print("Age: " + 25)` -> `TypeError: can only concatenate str (not "int") to str`
   - *Fix:* Either convert with `str(25)` -> `print("Age: " + str(25))`, pass as separate arguments `print("Age:", 25)`, or use an f-string (Topic 5).
4. **Assuming `bool("False")` is `False`:**
   - *Trap:* `"False"` is a 5-character non-empty string, so `bool("False")` evaluates to **`True`**!

### 5. Assignment Questions (Topic 4)

**Easy:**
1. Create `a = "10"` and `b = "20"`. Print `a + b` (concatenation), then convert both to integers and print their mathematical sum.
2. Create `num = 7.89`. Print `type(num)`, convert `num` to an `int` stored in `whole_num`, and print `whole_num` and `type(whole_num)`.
3. Convert `0`, `1`, `""`, `"0"`, and `None` using `bool(...)` and print all 5 results.

**Medium:**
4. You are given `score_str = "89.5"`. Convert it into a floating-point number, add `5.5` to it, and print a sentence using `+` concatenation that says: `"Final score: 95.0"`.
5. Given `hours = "4"` and `rate = "18.50"`, compute `pay` as a number, then print `type(pay)` and `"Weekly pay: <pay>"`.
6. Predict what each line prints **before** running it, then test in Python:
   ```python
   print(int(True) + int(True))
   print(str(5) + str(5))
   print(int(float("7.9")))
   print(bool(" "))
   ```

**Logic Challenges:**
7. Look closely at `print(bool(" "))` from question 6 (a string containing a single space character). Why did it evaluate to `True` instead of `False`? Write a clear explanation in comments, contrasting `""` vs `" "`.
8. Suppose you have `age = 21` and `years_to_add = "9"`. Show **two different ways** to produce the integer `30`, and **one way** to produce the string `"219"` without changing the original two variables.

---

## Topic 5: User Input & Output Formatting

### 1. Simple Explanation & Real-World Analogy
Up to now, every value in our scripts was hardcoded (typed right into the code). Real programs interact with people!
- **`input()`** is like handing a blank notepad and pen to the user and saying: *"Write something here and press Enter when you're done."*
  - **Golden Rule of `input()`:** Whatever the user writes on that notepad—whether `"Alice"`, `"42"`, or `"3.14"`—is handed back to your program as a **string (`str`)**.
- **f-strings (Formatted String Literals)** are like fill-in-the-blank templates (`f"Hello, {name}!"`). You write an `f` right before the opening quote, and put variable names or expressions inside `{curly braces}`. Python evaluates what is inside `{...}` and neatly plugs the result into the sentence.

### 2. Syntax & How the Logic Works
```python
name = input("What is your name? ")
birth_year_text = input("What year were you born? ")
birth_year = int(birth_year_text)
age_in_2030 = 2030 - birth_year
print(f"Hi {name}! In 2030 you will be {age_in_2030} years old.")
```

**Step-by-step execution (assuming the user types `Sara` then `2004`):**
1. **Line 1:** Python displays `What is your name? ` and **pauses**. The user types `Sara` and presses Enter. `input()` returns the string `"Sara"`. Label `name` attaches to `"Sara"`.
2. **Line 2:** Python displays `What year were you born? ` and pauses. The user types `2004` and presses Enter. `input()` returns the **string `"2004"`** (NOT the number `2004`!). Label `birth_year_text` attaches to `"2004"`.
3. **Line 3:** `int("2004")` converts `"2004"` into the integer `2004`. Label `birth_year` attaches to `2004`.
4. **Line 4:** `2030 - 2004` evaluates to `26`. Label `age_in_2030` attaches to `26`.
5. **Line 5:** Python sees the `f` prefix before `"..."`. It scans the string, replaces `{name}` with `"Sara"`, replaces `{age_in_2030}` with `"26"`, and prints: `Hi Sara! In 2030 you will be 26 years old.`

**Bonus f-string formatting tricks:**
- You can put expressions directly inside `{}`: `f"Next year: {age + 1}"`
- You can format decimal places with `:.2f` (2 digits after the decimal point): `f"Price: ${total:.2f}"` (e.g., `13.5` prints as `$13.50`).

### 3. Progressive Examples

#### Example 1 (Basic)
```python
city = input("Which city do you live in? ")
print(f"I heard {city} is lovely this time of year!")
```
**Sample Run:**
```text
Which city do you live in? Seattle
I heard Seattle is lovely this time of year!
```

#### Example 2 (Practical Logic)
```python
# Simple Restaurant Tip Calculator

# Read the bill amount and immediately convert the returned string to float
bill = float(input("Enter total bill amount ($): "))

# Read tip percentage (e.g., 15 for 15%) as a float
tip_percent = float(input("Enter tip percentage (e.g. 15): "))

# Calculate tip and final total
tip_amount = bill * (tip_percent / 100)
final_total = bill + tip_amount

# Display currency nicely rounded to 2 decimal places using :.2f
print(f"Tip amount:  ${tip_amount:.2f}")
print(f"Final total: ${final_total:.2f}")
```
**Sample Run:**
```text
Enter total bill amount ($): 48.50
Enter tip percentage (e.g. 15): 18
Tip amount:  $8.73
Final total: $57.23
```

### 4. Common Beginner Mistakes
1. **Forgetting to convert `input()` before doing math:**
   - *Wrong:*
     ```python
     age = input("Age: ")
     print(age + 1)   # TypeError! "20" + 1 fails!
     ```
   - *Fix:* Wrap `input()` in `int(...)` or `float(...)`: `age = int(input("Age: "))`.
2. **Multiplying a string by a number without noticing!**
   - *Sneaky Bug:*
     ```python
     qty = input("Quantity: ")   # User types 3 -> qty is "3"
     print(qty * 4)              # Prints "3333" instead of 12!
     ```
   - *Why:* In Python, `"text" * 4` repeats the string 4 times! Because Python didn't crash, beginners think the math worked—when it actually repeated characters.
   - *Fix:* Always convert numeric inputs (`int(qty)` or `float(qty)`) right away.
3. **Forgetting the `f` before an f-string:**
   - *Wrong:* `print("Hello, {name}!")` -> literally prints `Hello, {name}!`
   - *Fix:* Put `f` directly before the opening quote: `print(f"Hello, {name}!")`.
4. **No trailing space inside the `input()` prompt:**
   - *Ugly UI:* `input("Enter name:")` makes the user type jammed right against the colon (`Enter name:Alice`).
   - *Fix:* Add a space at the end: `input("Enter name: ")`.

### 5. Assignment Questions (Topic 5)

**Easy:**
1. Ask the user for their favorite color and favorite food using two `input()` calls, then print `"You love <color> and eating <food>!"` using an f-string.
2. Ask the user for two whole numbers, convert them to `int`, and print `"The sum of <a> and <b> is <sum>."` using an f-string.
3. Ask the user for a word and a repeat count (an integer), then print the word repeated that many times using `*`.

**Medium:**
4. Build a **Rectangle Area & Perimeter Calculator**: ask the user for `length` and `width` (allow decimals with `float`), then print both the area and perimeter formatted to 2 decimal places (`:.2f`).
5. Ask the user for a temperature in Celsius (`float`), convert it to Fahrenheit using the formula $F = C \times \frac{9}{5} + 32$, and print `"25.0°C is 77.0°F"` (formatted to 1 decimal place with `:.1f`).
6. Ask the user for their `annual_salary` (`float`) and calculate their `monthly_salary`. Print the result cleanly formatted as currency with 2 decimal places (`$...`).

**Logic Challenges:**
7. **Split-the-Bill Calculator:** Ask the user for: (a) total bill amount, (b) tip percentage, and (c) number of friends splitting the bill (`int`). Calculate the total with tip and how much **each person** pays, formatted to 2 decimal places. Explain in comments what happens if the user types `"100"` vs `"100.50"` and why `float()` handles both while `int()` would crash on `"100.50"`.
8. Ask the user to type a number (for example, `7`), and **without converting it yet**, print `type()` of the raw input, then convert it to `float`, then convert that to `int`, printing the value and type at each stage. Try entering `7.9` when you run it and explain in comments why `int(input(...))` would fail on `7.9` while `int(float(input(...)))` succeeds (and what data gets lost!).

---

## Topic 6: Operators & Order of Operations

### 1. Simple Explanation & Real-World Analogy
Operators are the **verbs and decision-makers** of Python—symbols and words that take one or two values and produce a new result. They fall into four everyday groups:
1. **Arithmetic operators:** Calculator buttons (`+`, `-`, `*`, `/`, `//`, `%`, `**`).
2. **Assignment shorthand:** Fast ways to update a variable (`score += 10` means "increase `score` by 10").
3. **Comparison operators:** Asking yes/no questions (`==`, `!=`, `>`, `<`, `>=`, `<=`). They *always* answer with a Boolean (`True` or `False`).
4. **Logical operators:** Combining yes/no answers (`and`, `or`, `not`)—like security rules: *"Allow entry if the person has a ticket **and** is at least 18, **or** has a VIP pass."*

### 2. Syntax & How the Logic Works

#### A. Arithmetic Operators
| Operator | Name | Example | Result | Logic Note |
| :---: | :--- | :--- | :--- | :--- |
| `+` | Addition | `7 + 2` | `9` | |
| `-` | Subtraction | `7 - 2` | `5` | |
| `*` | Multiplication | `7 * 2` | `14` | |
| `/` | True Division | `8 / 2` | `4.0` | **Always** returns a `float`, even when it divides evenly! |
| `//` | Floor Division | `7 // 2` | `3` | Divides and rounds **down** to the nearest whole number (`-7 // 2` -> `-4`). |
| `%` | Modulo (Remainder) | `7 % 2` | `1` | Gives **only the remainder** after whole division (`7 = 3*2 + 1`). |
| `**` | Exponent (Power) | `2 ** 3` | `8` | `2` raised to the power of `3` (`2 * 2 * 2`). |

> **Why `%` (Modulo) is a superpower in programming:**
> - **Even vs. Odd:** `n % 2 == 0` is `True` when `n` is even, `False` when odd!
> - **Divisibility:** `n % 5 == 0` checks if `n` is a multiple of 5.
> - **Clock wrap-around & units:** `135` minutes is `135 // 60` = `2` hours and `135 % 60` = `15` minutes!

#### B. Shorthand Assignment Operators
Instead of writing `count = count + 1`, you can write:
- `count += 1` (same as `count = count + 1`)
- `count -= 2` (same as `count = count - 2`)
- `price *= 1.1` (same as `price = price * 1.1`)
- `total /= 2` (same as `total = total / 2`)

#### C. Comparison Operators (Always produce `bool`: `True` or `False`)
- `a == b`: Is `a` equal to `b`? *(Double `==`, NOT single `=`!)*
- `a != b`: Is `a` **not** equal to `b`?
- `a > b` / `a < b`: Strictly greater than / less than.
- `a >= b` / `a <= b`: Greater than or equal to / less than or equal to.
- *Python bonus:* Chained comparisons work naturally! `10 <= x <= 20` checks if `x` is between 10 and 20 (inclusive).

#### D. Logical Operators (`and`, `or`, `not`)
- **`A and B`:** `True` **only if BOTH** `A` and `B` are `True`.
- **`A or B`:** `True` **if AT LEAST ONE** of `A` or `B` is `True`.
- **`not A`:** Flips the truth value (`not True` -> `False`, `not False` -> `True`).

#### E. Order of Operations (Precedence) — From Highest to Lowest
1. Parentheses: `(...)` *(evaluated innermost first)*
2. Exponents: `**`
3. Multiplication / Division / Floor / Modulo: `*`, `/`, `//`, `%` *(left to right)*
4. Addition / Subtraction: `+`, `-` *(left to right)*
5. Comparisons: `==`, `!=`, `<`, `<=`, `>`, `>=`
6. `not`
7. `and`
8. `or`

**Trace this complex expression step by step:**
`result = 10 + 2 * 3 > 15 and not False`
1. Multiplication first: `2 * 3` -> `6`
   -> `10 + 6 > 15 and not False`
2. Addition next: `10 + 6` -> `16`
   -> `16 > 15 and not False`
3. Comparison next: `16 > 15` -> `True`
   -> `True and not False`
4. `not` before `and`: `not False` -> `True`
   -> `True and True`
5. `and` last: `True and True` -> **`True`**!

### 3. Progressive Examples

#### Example 1 (Basic)
```python
cookies = 17
friends = 5

per_friend = cookies // friends   # Whole cookies each friend gets -> 3
leftover = cookies % friends      # Remainder left in the jar -> 2

print(f"Each friend gets {per_friend} cookies, with {leftover} left over.")
print(f"Is leftover even? {leftover % 2 == 0}")
```
**Output:**
```text
Each friend gets 3 cookies, with 2 left over.
Is leftover even? True
```

#### Example 2 (Practical Logic)
```python
# Theme Park Ride Eligibility Checker (purely using boolean expressions!)

height_cm = int(input("Enter your height in cm: "))
age = int(input("Enter your age: "))
has_adult = input("Accompanied by an adult? (yes/no): ") == "yes"

# Rule 1: Must be at least 120 cm tall to ride safely
tall_enough = height_cm >= 120

# Rule 2: Must be at least 12 years old, OR have an adult with them
age_ok = age >= 12 or has_adult

# Final decision: BOTH safety rule and age/adult rule must be True
# Using intermediate boolean variables makes complex logic easy to read and debug!
can_ride = tall_enough and age_ok

print(f"Tall enough (>=120cm): {tall_enough}")
print(f"Age/adult check passed: {age_ok}")
print(f"Allowed on ride: {can_ride}")
```
**Sample Run:**
```text
Enter your height in cm: 130
Enter your age: 10
Accompanied by an adult? (yes/no): yes
Tall enough (>=120cm): True
Age/adult check passed: True
Allowed on ride: True
```

### 4. Common Beginner Mistakes
1. **Confusing `=` (assign) with `==` (compare):**
   - *Wrong:* `is_five = (x = 5)` -> `SyntaxError`
   - *Fix:* Use `=` to give a variable a value, and `==` to ask *"are these equal?"*.
2. **Writing `x == 1 or 2` expecting Python to check "if x is 1 or x is 2":**
   - *Sneaky Bug:*
     ```python
     x = 5
     print(x == 1 or 2)   # Does NOT print False! Prints 2!
     ```
   - *Why:* Precedence evaluates `x == 1` (`False`) first, leaving `False or 2`. Since `2` is truthy, Python returns `2`!
   - *Fix:* Write both comparisons out completely: `x == 1 or x == 2`.
3. **Forgetting parentheses in math formulas:**
   - *Wrong:* `average = a + b + c / 3` (only divides `c` by 3!)
   - *Fix:* `average = (a + b + c) / 3`. When in doubt, add parentheses—they make your intent crystal clear!
4. **Confusing `/` and `//`:**
   - `10 / 4` is `2.5` (float), whereas `10 // 4` is `2` (int). And remember `10 / 2` is `5.0` (float), not `5`!

### 5. Assignment Questions (Topic 6)

**Easy:**
1. Ask the user for an integer `n`. Print whether `n` is greater than `100` (`True`/`False`) and whether `n` is divisible by `3` (`True`/`False`).
2. Start with `health = 100`. Use shorthand operators (`-=`, `+=`, `*=`) to: subtract `35` damage, add `15` potion healing, and multiply by `2` for a shield boost. Print `health` after each step.
3. Evaluate these expressions on paper first, then verify with `print()`:
   - `2 + 3 * 4 ** 2`
   - `(2 + 3) * 4 ** 2`
   - `19 // 5` and `19 % 5`
   - `not (5 > 3 and 2 == 4)`

**Medium:**
4. **Time Converter:** Ask the user for a total number of **seconds** (e.g., `3665`). Using `//` and `%`, calculate and print how many **hours**, **minutes**, and **remaining seconds** that equals (e.g., `1 hour(s), 1 minute(s), 5 second(s)`).
5. **Exam Pass Checker:** Ask for `score` (`0–100`) and `attendance_percent` (`0–100`). Compute a boolean `passed` that is `True` only if `score >= 50` **and** `attendance_percent >= 75`, **or** if `score >= 90` (honors override regardless of attendance). Print `passed`. Pay careful attention to parentheses (`and` vs `or` precedence)!
6. Ask the user for a number `x` (`float`). Using a single chained comparison, check whether `x` is strictly between `10` and `50` (not including `10` or `50`), and print the boolean result.

**Logic Challenges:**
7. **24-Hour Clock Wrap-Around:** Suppose the current hour on a 24-hour clock is `current_hour = 21` (9 PM). Ask the user how many hours forward to wait (`wait_hours`, e.g. `50`). Using `%`, compute the exact new hour on a 0–23 clock (for `21 + 50`, the clock lands on `23`—11 PM). Test it with `wait_hours = 3` (should give `0`, midnight!) and `wait_hours = 100`.
8. **Leap Year Logic Expression (No `if` statements!):** In the Gregorian calendar, a year is a leap year if:
   - It is divisible by `4` **AND** NOT divisible by `100`, **OR** it is divisible by `400`.
   Write a script that asks the user for a `year` (`int`), stores the result in a boolean variable `is_leap_year` using a single logical expression, and prints `f"{year} is a leap year: {is_leap_year}"`. Test your expression on `2000` (`True`), `1900` (`False`), `2024` (`True`), and `2023` (`False`)!

---

*Once you finish any topic's assignments (or the whole module!), paste your solutions right in our chat. I will review your logic line by line and give you feedback before we move on to **Module 02: Control Flow**!*
