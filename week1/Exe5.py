# Day 5 — NumPy basics: axis reductions and broadcasting
#
# Goal: use NumPy to compute column-wise mean and std, and demonstrate broadcasting to normalize an array (z-score).
# Difficulty: Easy — 30–60 min
#
# Problem: given 2D array shape (n, d), compute (means, stds) along axis 0 and return normalized array (arr - means) / stds.


import numpy as np

def normalize_columns(a):
    m = a.mean(axis=0)
    std = np.std(a, axis=0)
    return (a-m)/std, m, std

a = np.array([[1,2],[3,4]])
norm, m, s = normalize_columns(a)
assert np.allclose(m, np.array([2.0,3.0]))
assert norm.shape == a.shape
print("Day5 OK")
