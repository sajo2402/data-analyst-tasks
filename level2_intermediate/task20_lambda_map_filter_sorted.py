"""Practice lambda functions with sorting, filtering, and mapping."""
# The lambda sort key selects each student's mark.
students = [('Asha',82),('Ravi',45),('Meena',91),('Kiran',67)]
sorted_students = sorted(students, key=lambda item: item[1], reverse=True)
passed = list(filter(lambda item: item[1] >= 50, students))
graced = list(map(lambda item: (item[0], min(item[1] + 5, 100)), students))
larger = lambda a, b: a if a >= b else b
print("Sorted:", sorted_students)
print("Passed:", passed)
print("Grace:", graced)
print("Larger:", larger(12, 8))
