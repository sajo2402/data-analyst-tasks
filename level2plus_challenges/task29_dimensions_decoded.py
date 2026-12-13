"""Inspect shape changes in 1D, 2D, 3D NumPy arrays."""
import numpy as np

one_d = np.arange(6)
# Expected shape: (6,), ndim: 1
print("1D:", one_d.shape)
two_d = np.arange(12).reshape(3, 4)
# Expected shape: (3, 4), ndim: 2
print("2D:", two_d.shape)
three_d = np.arange(24).reshape(2, 3, 4)
# Expected shape: (2, 3, 4), ndim: 3
print("3D:", three_d.shape)

a = np.arange(24).reshape(2, 3, 4)
print("a[0]:", a[0].shape)                 # (3, 4)
print("a[:,0,:]:", a[:, 0, :].shape)       # (2, 4)
print("a[...,1]:", a[..., 1].shape)        # (2, 3)
print("sum axis 0:", a.sum(axis=0).shape)  # (3, 4)
print("sum axis 1:", a.sum(axis=1).shape)  # (2, 4)
print("sum axis 2:", a.sum(axis=2).shape)  # (2, 3)
print("reshape:", a.reshape(6, 4).shape)
print("flatten:", a.flatten().shape)
print("expand dims:", np.expand_dims(a, 0).shape)
print("a[1,2,3]:", a[1, 2, 3])
# The first index selects block, the second selects row, and the third selects column.
