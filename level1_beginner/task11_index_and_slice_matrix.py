"""Use NumPy indexing and slicing to extract parts of a 5x5 matrix."""
import numpy as np

# Rows and columns use zero-based indexes.
arr = np.arange(1, 26).reshape(5, 5)
print("(a)", arr[0, :])
print("(b)", arr[:, 4])
print("(c)")
print(arr[1:4, 1:4])
print("(d)", arr[2, 3])
print("(e)", arr[::2, ::2])
print("(f)", np.diag(arr))
