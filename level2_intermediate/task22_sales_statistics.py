"""Calculate NumPy statistics for a 4x3 sales array."""
import numpy as np
# Axis 1 summarizes each store, while axis 0 summarizes each month.
sales = np.array([[120,135,150],[98,110,105],[200,180,220],[75,90,85]])
store_totals = sales.sum(axis=1)
month_totals = sales.sum(axis=0)
overall_mean = sales.mean()
std = sales.std()
flat_index = sales.argmax()
max_position = tuple(int(index) for index in np.unravel_index(flat_index, sales.shape))
cumulative = np.cumsum(sales, axis=1)
stores_above_average = np.where(store_totals > store_totals.mean())[0]
print("Store totals:", store_totals)
print("Month totals:", month_totals)
print(f"Overall mean: {overall_mean:.2f}")
print(f"Std: {std:.2f}")
print("Max:", sales.max(), "at", max_position)
print("Cumulative:", cumulative)
print("Stores above average total:", stores_above_average)
