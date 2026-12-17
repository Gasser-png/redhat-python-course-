numbers = set()
duplicates = 0

while True:
    user_input = input("Enter a number (or 'end' to finish): ")
    if user_input.lower() == "end":
        break
    num = int(user_input)
    if num in numbers:
        duplicates += 1
    else:
        numbers.add(num)

print("Final set:", numbers)
print("Duplicates skipped:", duplicates)