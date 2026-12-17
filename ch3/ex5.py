digits_map = {
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
}

number = input("Enter a number: ")
words = [digits_map[ch] for ch in number if ch in digits_map]

print(" ".join(words))