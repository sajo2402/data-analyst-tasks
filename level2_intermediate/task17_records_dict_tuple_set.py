"""Use dictionaries, sets, averages, tuple immutability, and top-performer logic."""
scores = {'Asha': [80,90,70], 'Ravi': [65,75,85], 'Meena': [92,88,95]}
averages = {}
for name, marks in scores.items():
    average = round(sum(marks) / len(marks), 2)
    averages[name] = average
    print(f"{name} {average}")
topper = max(averages, key=averages.get)
print("Topper:", topper)

python = {'Asha','Ravi','Kiran','Divya'}
sql = {'Ravi','Meena','Divya','Arun'}
print("In both:", sorted(python & sql))
print("In either:", sorted(python | sql))
print("Only python:", sorted(python - sql))
print("Exactly one:", sorted(python ^ sql))

point = (3, 4)
try:
    # This assignment fails because tuples cannot be changed after creation.
    point[0] = 10
except TypeError as error:
    print(type(error).__name__ + ":", error)
