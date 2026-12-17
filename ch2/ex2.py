lucky_num = input("Enter your lucky number: ")

# Remove a leading '+' or '-' to handle negative numbers properly
clean_num = lucky_num.lstrip("+-")

if clean_num.isdigit() and lucky_num not in ("+", "-"):
    print(f"That is a valid integer with {len(clean_num)} digit(s).")
else:
    print("That is NOT an integer.")