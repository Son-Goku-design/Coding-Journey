"""
Easy (for + range + Accumulator):
 Ask the user for a positive integer n, then use a for loop to calculate and print the sum of all even numbers from 1 to n (inclusive).
"""

# Asking User for an int nummer
num = int(input("Enter an integer: "))

sum_num = 0

for i in range(num + 1):
    if i % 2 == 0:
        sum_num += i

# Printing the sum of positive integers
print(f"The sum of Even Numbers till {num}: {sum_num}")
