def get_max_length(strings):
    if not strings:
        return 0
    return max(len(s) for s in strings)


words = ["apple", "banana", "cherry", "watermelon", "fig"]
width = get_max_length(words)

for word in words:
    print(word.rjust(width))