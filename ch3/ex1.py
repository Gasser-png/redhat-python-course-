first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"]

days = []
for i in range(len(first)):
    days.append(first[i] + second[i])

print(days)