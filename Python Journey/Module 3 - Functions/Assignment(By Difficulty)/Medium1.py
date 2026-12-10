"""
Medium 1 (Multiple Return Values + Loops): 
Write a function analyze_range(start, end) that loops from start to end (inclusive) and returns two values: 
even_count and odd_sum (how many even numbers exist in that range, and the sum of all odd numbers in that range). 
Unpack both returned values into variables and print them.
"""

def analyze_range(start, end):
    even_count = 0
    odd_sum = 0
    for i in range(start, end + 1):
        if i % 2 == 0:
            even_count += 1
        else:
            odd_sum += i
    return even_count, odd_sum

even_num_count, odd_num_sum = analyze_range(1, 10)
print(f"There are {even_num_count} numbers in given range.")
print(f"The sum of all odd numbers is {odd_num_sum} in given range.")