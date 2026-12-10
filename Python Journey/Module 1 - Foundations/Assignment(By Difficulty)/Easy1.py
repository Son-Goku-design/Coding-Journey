"""
Easy (Variables, Types & f-strings):
 Create variables for a store item (item_name, unit_price, quantity, in_stock).
   Subtract 2 from quantity using -=, compute inventory_value, and print a clean summary using an f-string with :.2f.
"""
item_name = "Mac-Book"
unit_price = 2400.00
quantity = 3
in_stock = 40

quantity -= 2
inventory_value = quantity * unit_price

print(f"Total Price of {quantity} {item_name} is: {inventory_value}")