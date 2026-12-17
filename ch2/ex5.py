raw_input = input("Enter multiple numbers separated by spaces: ")
numbers = raw_input.split()

print("Positive numbers:")
for item in numbers:
    num = float(item)
    if num > 0:
        print(num)