def find_common(list1, list2):
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common


a = [1, 2, 3, 4, 5, 3]
b = [3, 4, 5, 6, 7]
print("Common elements:", find_common(a, b))  # [3, 4, 5]