# Body Mass Index

# Asking user for input
gewicht = float(input("Enter your body weight. "))
groesse = float(input("Enter your body size: "))

# Calculating BMI
bmi = gewicht / (groesse**2)

# Printing result
print("--- BMI ---\n")
print(f"Dein Gewicht: {gewicht:.2f} kg")
print(f"Dein Groesse: {groesse:.2f} ft")
print(f"BMI : {bmi:.2f}")