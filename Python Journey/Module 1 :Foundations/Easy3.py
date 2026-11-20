"""
**Easy:**
1. Create one variable for each of the 5 primitive types (`int`, `float`, `str`, `bool`, `None`), using descriptive `snake_case` names for a movie ticket booking. Print all five.
2. What is the difference between `0`, `0.0`, `"0"`, and `None`? Explain in comments inside a `.py` file.
3. Rewrite `distance = 149,600,000` cleanly in Python using underscore separators so it represents one hundred forty-nine million six hundred thousand as a single `int`, and print it.
"""

# Task 1
num_of_ticket = 3
price_of_ticket = 5.4567
name_of_movie = "Avengers: Doomsday"
is_worthwhile = True
next_part_of_movie = None
print("Task 1")
print("---------- Movie Ticket ----------")
print(f"Number of tickets: {num_of_ticket}")
print(f"Price of each ticket: ${price_of_ticket:.2f}")
print(f"Name of The Movie: {name_of_movie}")
print(f"Is it worth to watch?: {is_worthwhile}")
print(f"Will there be next part: {next_part_of_movie}")
print("----------------------------------")

# Task 2