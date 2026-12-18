def custom_sum(*args):
    total = 0
    for num in args:
        total += num
    return total


print("Sum:", custom_sum(10, 20, 30, 40))
print("Sum:", custom_sum(5, 2.5, 7.5))