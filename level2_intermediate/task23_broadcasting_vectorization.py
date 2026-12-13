"""Use NumPy broadcasting and vectorized operations to calculate bills."""
import numpy as np
prices = np.array([250, 400, 120])
# shape (4, 3)
qty = np.array([[2,1,5],[0,3,2],[4,4,1],[1,0,6]])
# qty shape (4, 3), price shape (3,), multiplication broadcasts to (4, 3)
bill = (qty * prices).sum(axis=1)
# bill shape (4,)
gst = bill * 1.18
# gst shape (4,)
discounted_pre_gst = np.where(bill > 2000, bill * 0.90, bill)
final = discounted_pre_gst * 1.18
print("Bill:", bill)
print("Final:", np.array([round(value, 2) for value in final]))
