"""
Easy 1 (def, Parameters & return): 
Write a function rectangle_area(width, height) with a short docstring that returns (not prints!) the area. 
Ask the user for width and height (float), call your function, and print the returned area formatted to 2 decimal places (:.2f).
"""

# Function returning area 
def rectangle_area(width, height):
    return width * height

print()
print("Area of Rectangle")

# Asking User for height and width
width = float(input("Enter the width of rectangle(in meters): "))
height = float(input("Enter the height of rectangle(in meters): "))

# Calling and assigning value 
area = rectangle_area(width, height)

# Printing Rectangle's Area
print(f"Area of Rectangle with {width:.2f} width & {height:.2f} height : {area:.2f} m²")