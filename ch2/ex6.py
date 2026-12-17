low = int(input("Enter the lower limit: "))
high = int(input("Enter the higher limit: "))
step = int(input("Enter the step: "))

for num in range(low, high + 1, step):
    print(num)