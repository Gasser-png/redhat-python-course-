def filter_positive(numbers):
    return [num for num in numbers if num > 0]


sample = [-4, 0, 7, 12, -2, 3]
print("Original:", sample)
print("Positive only:", filter_positive(sample))