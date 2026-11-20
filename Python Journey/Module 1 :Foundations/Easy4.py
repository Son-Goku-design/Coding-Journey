"""
**Easy:**
1. Create `a = "10"` and `b = "20"`. Print `a + b` (concatenation), then convert both to integers and print their mathematical sum.
2. Create `num = 7.89`. Print `type(num)`, convert `num` to an `int` stored in `whole_num`, and print `whole_num` and `type(whole_num)`.
3. Convert `0`, `1`, `""`, `"0"`, and `None` using `bool(...)` and print all 5 results.
"""

# # Task 1
print("Task1")
a = '10'
b = '20'
print(a + b)

# Converting a & b into integers
print(int(a) + int(b))
print()


# Task 2
print("Task 2")
num = 7.89
print(f"Type of Data{num}: {type(num)}")
whole_num = int(num)
print(f"Type of Data{whole_num}: {type(whole_num)}\n")


# Task 3
print("Task 3")
n = 0
m = 1
s = ""
z = "0"
x = None
print(f"n is: {bool(n)}")
print(f"m is: {bool(m)}")
print(f"s is: {bool(s)}")
print(f"z is: {bool(z)}")
print(f"x is: {bool(x)}")