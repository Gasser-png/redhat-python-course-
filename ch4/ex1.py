def get_positive_int():
    user_input = input("Enter a positive integer: ")
    if user_input.isdigit():
        num = int(user_input)
        if num > 0:
            return num
    return 0


value = get_positive_int()
if value == 0:
    print("Error: Invalid input. Please enter a positive integer.")
else:
    print("Valid number:", value)