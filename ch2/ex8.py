num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

if num1 > num2:
    num1, num2 = num2, num1

total = 0
for n in range(num1, num2 + 1):
    total += n

print(f"Sum from {num1} to {num2}: {total}")