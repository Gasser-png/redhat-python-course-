lucky_num = input("Enter your lucky number: ")

if lucky_num.lstrip("+-").isdigit() and lucky_num not in ("+", "-"):
    print("Thank you! That is a valid integer.")
else:
    print("That is NOT an integer.")