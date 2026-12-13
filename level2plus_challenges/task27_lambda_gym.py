"""Convert functions to lambdas and practice sorting, map, and filter."""
sq = lambda x: x * x
is_pass = lambda m: m >= 50
full = lambda f, l: f + " " + l

words = ['sql','excel','numpy','python']
print("Sort words:", sorted(words, key=lambda word: len(word)))
people = [('Asha',20),('Ravi',18),('Meena',22)]
print("Sort people:", sorted(people, key=lambda person: person[1]))
print("Longest:", max(words, key=lambda word: len(word)))

numbers = [3,8,12,5,20]
result = list(map(lambda n: n * n, filter(lambda n: n > 5, numbers)))
print("Map/filter:", result)
print("Square:", sq(6), "Pass:", is_pass(55), "Name:", full("Asha", "Rao"))
# Use a normal def for complex logic, multiple statements, or reusable code with a clear name.
