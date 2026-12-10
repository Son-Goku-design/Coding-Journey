"""
Easy (input() + Type Conversion):
 Ask the user for their name and birth_year (int),
 calculate their age in 2030, and print "Hi <name>,
 in 2030 you will be <age> years old!".
"""
# Asking User for input
name = input("Enter your name: ")
birth_year = int(input("Enter the birth year: "))

# Calculating the age in 2030
age = 2030 - birth_year

# Printing the age 
print(f"Hi {name}, in 2030 you will be {age} years old!")