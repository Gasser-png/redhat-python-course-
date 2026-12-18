def boost_values(amount, data):
    for key in data:
        data[key] += amount


scores = {"math": 80, "physics": 75, "chemistry": 90}
boost_values(5, scores)
print("Updated dictionary:", scores)