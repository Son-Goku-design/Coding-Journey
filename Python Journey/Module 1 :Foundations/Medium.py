"""
**Medium:**
4. Print a 4-line text "business card" box made out of dashes (`-`) and pipes (`|`) displaying a fictional name and job title inside.
5. Write a script that prints the phrase `Python says: "Hello!"` (notice that the double quotes around `Hello!` must actually appear in the output!). *Hint: think about single quotes `'...'` vs double quotes `"..."`.*
6. Predict on paper what this code outputs **before** running it, then run it to verify and explain why in a comment:
   ```python
   # print("A")
   print("B") # print("C")
   print("D", "E")
   ```
"""
# Printing a 4-line Business Card box
print("-" * 29)
print("------  Business Card  ------")
print("|.                          |")
print("-" * 29)
print()

# Printing (Python says: "Hello!")
print('Python says: "Hello!"')
print()

# Predicting and Running Given Code
# print("A") -> Is a comment
print("B") # print("C") -> is a comment but print("B") prints B
print("D", "E") # Prints: D E