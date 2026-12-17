unique_words = set()

while True:
    line = input("Enter a line of text (or 'end' to finish): ")
    if line.lower() == "end":
        break
    words = line.split()
    unique_words.update(words)

sorted_words = sorted(unique_words)
print("Unique words (sorted):", sorted_words)
print("Total unique words:", len(unique_words))