"""
(b) Write build_receipt_footer(store_name, **extras) 
that prints the store name and loops through extras.items() to print any optional footer details 
(e.g., cashier="Maya", member_points=120).
"""
def build_receipt_footer(store_name, **extras):
    """Prints Store name and loops through key-values passed to function"""
    footer = f"Store Name: {store_name}\n"
    for key, value in extras.items(): # Inside function **extras is saved as normal dict
        footer += f"{key}: {value}\n"
    return footer # 

# Calling Function
print(build_receipt_footer("Staib", cashier="Brigitte", member_point=100))

# Trying multiple cashier
"""
Method 1: 2 Seperate receippts
# Calling function twice -> Same keyword can't be repeated here, or it will cause SyntaxError: keyword argument: cashier
print(build_receipt_footer("Staib", cashier="Brigitte", member_point=100))
print(build_receipt_footer("Staib", cashier="Tania", member_point=120))

Method 2: Both in 1 call using unique names 
# Each cashier as the key
print(build_receipt_footer("Staib", Brigitte=100, Tania=120))

Method 3: Multiple full records
records = [
    {"cashier": "Brigitte", "member_points": 100},
    {"cashier": "Tania", "member_points": 120}
]

# Passing a list of dicts(over loop)
for rec in records:
    print(build_receipt_footer("Staib", **rec))
"""