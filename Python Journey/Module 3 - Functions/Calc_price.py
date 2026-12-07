"""
Easy 2 (Default Parameters & Keyword Arguments): Write a function calculate_final_price(price, discount_percent=0, tax_percent=5) that returns the final price after subtracting the discount and then applying tax. Call and print results for three cases:
(a) Only passing price=100 (uses both defaults)
(b) Passing price=100 and a 20% discount positionally
(c) Calling with keyword arguments in custom order: tax_percent=10, price=200, discount_percent=15
"""

def calculate_final_price(price, discount_percent = 0, tax_percent = 5):
    return price * (1 - discount_percent/100) * (1 + tax_percent/100)

# Passing price = 100
print(f"Final Price: ${calculate_final_price(100)}")

# Passing price = 100 and 20% discount
print(f"Final Price After 20% Discount: ${calculate_final_price(100, 20):.2f}")

# Passing keyword arguments in custom order
print(f"Final Price: ${calculate_final_price(tax_percent = 10, price = 200, discount_percent = 15):.2f}")