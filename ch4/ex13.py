def find_nth_occurrence(a_list, target, occurrence_num):
    if occurrence_num < 1:
        raise ValueError("occurrence_num must be 1 or greater.")

    count = 0
    for index, value in enumerate(a_list):
        if value == target:
            count += 1
            if count == occurrence_num:
                return index

    raise ValueError(f"Occurrence #{occurrence_num} of {target!r} not found in list.")


nums = [10, 20, 30, 20, 40, 20, 50]
print("1st occurrence of 20:", find_nth_occurrence(nums, 20, 1))
print("2nd occurrence of 20:", find_nth_occurrence(nums, 20, 2))
print("3rd occurrence of 20:", find_nth_occurrence(nums, 20, 3))

try:
    find_nth_occurrence(nums, 20, 4)
except ValueError as e:
    print("Caught expected error:", e)