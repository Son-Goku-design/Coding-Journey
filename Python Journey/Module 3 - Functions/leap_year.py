"""
Easy 3 (Boolean Helper + Early Return): 
Write a function is_leap_year(year) that returns True if year is a leap year and False otherwise 
(Rule: divisible by 4, except years divisible by 100 unless they are also divisible by 400). 
Ask the user for a year and use your function in an if/else block to print a clear message.
"""

def is_leap_year(year):
    """Return True if year is a leap year, otherwise False."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

# Asking user for input
year = int(input("Enter the year: "))

if is_leap_year(year):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
