"""Analyze random student marks with NumPy."""
import numpy as np

np.random.seed(7)
marks = np.random.randint(28, 101, size=(30, 5))
subjects = ['Python','SQL','Excel','Stats','Viz']
print("Subjects:", subjects)
print("First student:", marks[0])

totals = marks.sum(axis=1)
averages = totals / 5
ranks = np.argsort(-totals) + 1
# rank list by student index, not just sorted student list
rank_by_index = np.argsort(np.argsort(-totals)) + 1
print("First student total:", totals[0])
print("Rank list:", rank_by_index.tolist())

toppers = np.argmax(marks, axis=0)
subject_averages = marks.mean(axis=0)
print("Toppers:", toppers)
print("Subject averages:", np.round(subject_averages, 2))

pass_mask = np.all(marks >= 35, axis=1)
failure_indexes = np.where(~pass_mask)[0]
print("Failures:", len(failure_indexes))
print("Failed indexes:", failure_indexes)

graced = np.where((marks >= 30) & (marks <= 34), marks + 5, marks)
graced = np.clip(graced, 0, 100)
pass_mask_after = np.all(graced >= 35, axis=1)
failure_indexes_after = np.where(~pass_mask_after)[0]
print("Failures after grace:", len(failure_indexes_after))

reshaped = marks.reshape(3, 10, 5)
original_group_averages = reshaped.mean(axis=(1, 2))
graced_reshaped = graced.reshape(3, 10, 5)
group_averages_after_grace = graced_reshaped.mean(axis=(1, 2))
print("Group averages:", np.round(group_averages_after_grace, 2))
print("Group averages from original marks:", np.round(original_group_averages, 2))
print("Group averages after grace:", np.round(group_averages_after_grace, 2))
