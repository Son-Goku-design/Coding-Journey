"""
Medium (Truthiness + continue + Sentinel):
 Keep asking the user to type words to count how many valid words they entered. 
 If they just press Enter (empty string "", Falsy!), print "Empty input ignored" and continue. 
 If they type "stop", break and print the total count.
"""

# Defining and Initializing Variables
count = 0

while True:
    user_input = input("Enter a word or text: ").strip()
    if not user_input:
        print("Empty String, Falsy!")
        continue
    elif user_input.lower() == "stop":
        break
    else:
        count += 1

# Printing the total Count
print(f"Number of times the User inputed string: {count}")