def positive(*args, num=0):
    count = 0
    for value in args:
        if value > num:
            count += 1
    return count


print(positive(5, -10, 10, -20, 30, num=0))  # 3
print(positive(5, 10, 15, num=7))           # 2