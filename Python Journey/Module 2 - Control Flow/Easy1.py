"""
Easy (Conditionals & Order):
 Ask the user for an age (int) and print "Child" (< 13), "Teen" (13–17), "Adult" (18–64), or "Senior" (65+). 
 Handle negative ages cleanly too!
"""

# Asking user for input
print("--- Age Checker ---\n")
age = int(input("Enter your age: "))

# Checking Age
if age > 0 and age < 13:
    print("Child")
elif age <= 17:
    print("Teen")
elif age <= 64:
    print("Adult")
else:
    print("Senior")
