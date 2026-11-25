"""
Logic Challenge (Nested Loops + Loop else):
 Ask the user for a limit (e.g., 20), and print every prime number from 2 up to that limit using a nested loop (for num in range(2, limit + 1): 
 with an inner divisor loop using break and else).
"""
# Logical Challenge
limit = int(input("Enter the upper limit: "))
count = 0
for i in range(2, limit + 1):
    # Inner loop checks for any divisor between 2 and i - 1
    for j in range(2, i):
        if i % j == 0:
            count +1
    
    if count > 1:
        break
    else: 
        print(i)

