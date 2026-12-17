sentence = input("Enter a sentence: ")

first_char = sentence[0]
last_char = sentence[-1]

print(f"First character: '{first_char}' - appears {sentence.count(first_char)} time(s)")
print(f"Last character: '{last_char}' - appears {sentence.count(last_char)} time(s)")