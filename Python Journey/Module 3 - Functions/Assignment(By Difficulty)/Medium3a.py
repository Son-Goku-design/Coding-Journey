"""
(a) Write multiply_all(*numbers) that returns the product of any number of arguments passed in (if no numbers are passed, return 1). Test it with 2 numbers, 4 numbers, and 0 numbers.
"""

def multiply_all(*numbers):
    """Returns the product of any numbers."""
    product = 1
    for num in numbers:
        product *= num

    return product

print(multiply_all(3,5)) # output: 15
print(multiply_all(2,3,4,5)) # output: 120
print(multiply_all()) # output: 1