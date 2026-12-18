def sum_and_average(*args):
    if not args:
        return (0, 0)
    total_sum = sum(args)
    average = total_sum / len(args)
    return (total_sum, average)


result = sum_and_average(10, 20, 30, 40)
print("Result (sum, average):", result)