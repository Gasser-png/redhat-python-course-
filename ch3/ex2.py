numbers = []

while True:
    user_input = input("Enter a number (or 'end' to finish): ")
    if user_input.lower() == "end":
        break
    numbers.append(int(user_input))

print(numbers)
print(sum(numbers))