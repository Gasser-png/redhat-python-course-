num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

start = min(num1, num2)
end = max(num1, num2)

total = 0
for n in range(start, end + 1):
    total += n

print(f"Sum from {start} to {end}: {total}")