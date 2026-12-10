"""
AI / ML Bonus (Feature Scaling & Linear Prediction): 
Ask the user for a house size sqft (float, e.g. 1500). 
Normalize it into [0, 1] using min_sqft = 500.0 and max_sqft = 3000.0 (scaled = (sqft - min_sqft) / (max_sqft - min_sqft)), 
then compute a simple linear price prediction pred_price = 350_000 * scaled + 100_000. 
Print both scaled (formatted to 4 decimals :.4f) and pred_price (formatted to 2 decimals :.2f).
"""
print()

# Asking User for input
house_size = float(input("Enter the house size in sqft: "))

# Normalizing the house size
min_sqft = 500.0
max_sqft = 3000.0
scaled = (house_size - min_sqft) / (max_sqft - min_sqft)

# Price Prediction
pred_price = 350_000 * scaled + 100_000

# Printing scaled house size and predicted price
print("-- Feature Scaling & Linear Prediction --\n")
print(f"Scaled House Size: {scaled:.4f}")
print(f"Predicted House Price: {pred_price:.2f}")
