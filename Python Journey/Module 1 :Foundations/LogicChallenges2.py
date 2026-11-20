"""
**Logic Challenges:**
7. Now try the **swap problem again (`a = 5`, `b = 12`)**, 
   but this time **do NOT use a third variable** (`temp`) and do NOT use Python's shortcut `a, b = b, a`
   solve it purely using arithmetic (`+` and `-`)! Trace each line to prove why it works.
8. A store starts with `stock = 50`. In the morning, it sells `12` units. 
   At noon, a delivery doubles whatever stock is currently left. 
   In the afternoon, `8` units are sold. Using only **one** variable named `stock` (no other variables), 
   update `stock` step by step and print the remaining stock after each event. 
"""

# Task 7
print("Task 7\n")

a = 5
b = 12
a = a + b # a = 17
b = a - b # b = 5
a = a - b # a = 12
print(f"a = {a}")
print(f"b = {b}\n")

# Task 8
print("Task 8\n")
stock = 50
stock -= 12 # At morning 12 Units sold
stock *= 2 # At noon 2 times remaining units stocked
stock -= 8 # At afternoon 8 units sold
print(f"Stocks at the end of day: {stock}")