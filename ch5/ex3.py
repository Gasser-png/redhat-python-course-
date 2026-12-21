import sys

items = sys.argv[1:]

if not items:
    print("Please enter some arguments to sort.")
else:
    items.sort()
    print("Sorted:", items)