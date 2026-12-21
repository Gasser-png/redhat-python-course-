import sys

raw_args = sys.argv[1:]

if not raw_args:
    print("Please enter numbers.")
else:
    values = [float(x) for x in raw_args]
    total = sum(values)
    avg = total / len(values)
    print("Total:", total)
    print("Average:", avg)