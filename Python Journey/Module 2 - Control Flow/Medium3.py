"""
Medium (while ... else + break):
 Build a 3-attempt PIN checker (secret PIN = "2468"). 
 If the user gets it right, print "Unlocked!" and break. If they use all 3 attempts without succeeding, let the else block print "Account locked."
"""

secret_pin = "2468"
attempts = 0

while attempts < 3:
    user_input = input("Enter the right pin: ")
    if user_input == secret_pin:
        print("Access Granted")
    elif attempts < 2:
        print("Access Denied! Please Try again!")
    else:
        print("Access Denied! Device locked!!")
    
    attempts += 1