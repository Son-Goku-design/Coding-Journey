"""
Medium (Boolean Expressions & Chained Comparisons — No if needed!): 
Ride Eligibility Checker: Ask for height_cm (int), age (int), and has_adult (input("With an adult? (yes/no): ") == "yes"). 
Store a single boolean can_ride that is True only when height_cm >= 120 and either 12 <= age <= 65 or has_adult is True. Print can_ride.
"""

# Asking User for input
height_cm = int(input("Enter your height: "))
age = int(input("Enter your age: "))
has_adult = input("With an adult?: (yes/no): ") == "yes"

# Checking Ride Eligibility
can_ride = height_cm >= 120 and (age >= 12 and age <= 65 or has_adult)

# Printing the result
print(f"Is eligible to ride: {can_ride}")