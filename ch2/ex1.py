num = input("Enter your number: ")

if num.lstrip("+-").isdigit() and num not in ("+", "-"):
    print("Thank you! That is a valid integer.")
else:
    print("That is NOT an integer.")