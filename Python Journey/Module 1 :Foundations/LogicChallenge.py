"""
Logic Challenge (Arithmetic Swap + Modulo Clock / Leap Year):
(a) Given a = 5 and b = 12, swap their values using only + and - (no third variable and no a, b = b, a).
(b) Given current_hour = 21 on a 0–23 clock, ask for wait_hours (int) and use % to compute the new hour.
"""

# Arithmetic Swap
a = 5
b = 12
a += b
b = a - b
a -= b

# Printing the values
print("--- Arithmetic Swap ---\n")
print(f"Value of a: {a}")
print(f"Value of b: {b}\n")


# Modulo Clock/ Leap Year
print("--- Modulo Clock ---\n")
current_hour = 21
wait_hours = int(input("Enter the num of hours to wait: "))
new_hours = (current_hour + wait_hours) % 24

# Printing the computed hours
print(f"New Hours: {new_hours}")
