"""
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
"""
# Task 4
print("Task 4")
x = 4
y = x + 3 # y = 7
x = 10
z = x + y # z = 17
y = z     # y = 17
print(x, y, z) # 10, 17, 17
print()

# Task 5
print("Task 5")
item_price = 15
quantity = 4
sub_total = item_price * quantity
discount = 10
final_total = sub_total - discount
print(f"Final Price of {quantity} Items: {final_total}")
print()

# Task 6
print("Task 6")
a = 5
b = 12
#Swapping their values
a, b = b, a
print(f"a = {a}")
print(f"b = {b}")