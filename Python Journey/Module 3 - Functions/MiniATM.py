"""
Medium 2 (Scope & Pure State Updates — Mini ATM Helper): Start with balance = 500.0 at the top level. Without using global, write two functions:
deposit(current_balance, amount) -> if amount > 0, returns the new balance; otherwise prints "Invalid deposit" and returns current_balance unchanged.
withdraw(current_balance, amount) -> if 0 < amount <= current_balance, returns the new balance; otherwise prints "Insufficient funds or invalid amount" and returns current_balance unchanged. Run a short while menu (1 Deposit, 2 Withdraw, 3 Exit) updating balance = deposit(...) / balance = withdraw(...) on each action.
"""

balance = 500.0

# Depositing Money
def deposit(current_balance, amount):
    """Add positive amount to current_balance and return the updated balance."""
    if amount > 0:
        return current_balance + amount
    print("Invalid Deposit!")
    return current_balance

# Withdrawing Money
def withdraw(current_balance, amount):
    """Subtract amount if valid and within balance; otherwise return current_balance unchanged."""
    if 0 < amount <= current_balance:
        return current_balance - amount
    elif amount > current_balance:
        print("Insufficient Funds!")
    else:
        print("Invalid amount!")
    return current_balance

# Menu to run program
while True:
    print(f"\n--- Mini ATM (Balance: ${balance:.2f}) ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Exit")

    wahl = int(input("Enter choice (1-3): "))

    if wahl == 1:
        amount = float(input("Enter deposit amount: "))
        balance = deposit(balance, amount)
        print(f"Current Balance: ${balance:.2f}")
    elif wahl == 2:
        amount = float(input("Enter withdraw amount: "))
        balance = withdraw(balance, amount)
        print(f"Current Balance: ${balance:.2f}")
    elif wahl == 3:
        print("Exiting the Program!")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
