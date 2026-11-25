"""
Medium (//, % & Arithmetic):
 Time Converter: Ask the user for a total number of seconds (int, e.g., 3665). 
 Using // and %, calculate and print how many hours, minutes, and remaining_seconds that equals.
"""

# Asking User for total number of seconds
total_seconds = int(input("Enter the total nubmer of Seconds: "))

# Calculating num of hours, min & sec
total_hours = total_seconds // 3600
leftovver_seconds = total_seconds % 3600
remain_minutes = leftovver_seconds // 60
remain_seconds = leftovver_seconds % 60

# Printing the results
print(f"Total Hours: {total_hours}")
print(f"Remaning Minutes: {remain_minutes}")
print(f"Left Over Seconds: {remain_seconds}")