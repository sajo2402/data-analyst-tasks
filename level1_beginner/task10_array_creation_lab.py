"""Explore NumPy array creation and array metadata."""
import numpy as np

# Store the examples together so their metadata can be printed consistently.
arrays = {
    "array": np.array([4, 8, 15, 16, 23, 42]),
    "zeros": np.zeros((3, 4)),
    "ones": np.ones((2, 3)),
    "arange": np.arange(0, 20, 2),
    "linspace": np.linspace(0, 1, 5),
    "reshape": np.arange(12).reshape(3, 4),
}
for name, array in arrays.items():
    print(name)
    print(array)
    print("shape:", array.shape, "ndim:", array.ndim, "size:", array.size, "dtype:", array.dtype)
