word_counts = {}

while True:
    line = input("Enter a line of text (or 'end' to finish): ")
    if line.lower() == "end":
        break
    for word in line.split():
        word_counts[word] = word_counts.get(word, 0) + 1

print("Sorted alphabetically:")
for word in sorted(word_counts):
    print(f"{word}: {word_counts[word]}")

print("\nSorted by frequency (highest to lowest):")
for word, count in sorted(word_counts.items(), key=lambda item: item[1], reverse=True):
    print(f"{word}: {count}")