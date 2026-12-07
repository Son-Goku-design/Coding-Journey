"""
(a) Write multiply_all(*numbers) that returns the product of any number of arguments passed in (if no numbers are passed, return 1). Test it with 2 numbers, 4 numbers, and 0 numbers.
"""

def multiply_all(*numbers):
    """Returns the product of any numbers."""
    for num in numbers:
        for a in numbers:
            print(f" {num} x {a} = { num * a}")

multiply_all(4)