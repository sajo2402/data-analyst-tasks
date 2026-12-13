"""Perform list operations on a list of marks and print statistics."""
# Apply each requested list mutation before calculating the summary.
marks = [78, 92, 65, 88, 45, 92]
marks.append(70)
marks.remove(45)
marks.insert(2, 99)
marks.sort(reverse=True)
print("After operations:", marks)
print("Max:", max(marks))
print("Min:", min(marks))
print("Sum:", sum(marks))
print("Average:", sum(marks) / len(marks))
print("Count of 92:", marks.count(92))
print("Index of 88:", marks.index(88))
