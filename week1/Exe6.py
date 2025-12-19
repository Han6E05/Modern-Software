# Day 6 — Vectorize a slow Python loop with NumPy
#
# Goal: convert a slow Python loop that computes pairwise squared distances into a vectorized NumPy implementation. Measure speedup.
# Difficulty: Medium — 45–90 min
#
# Problem: given X shape (n, d), compute pairwise squared distance matrix D shape (n, n) where D[i,j] = ||X[i]-X[j]||^2.


import numpy as np
import time

def pairwise_sqdist_loop(X):
    n = len(X)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            diff = X[i] - X[j]
            D[i][j] = diff.dot(diff).sum()
    return D


def pairwise_sqdist_vec(X):
    XX = (X**2).sum(axis=1)
    D = XX[:, None] + XX[None, :]
    D -= 2 * np.dot(X, X.T)
    D[D < 0] = 0.0
    return D

X = np.random.rand(300, 50)
t0 = time.time(); L = pairwise_sqdist_loop(X); print("loop", time.time()-t0)
t0 = time.time(); V = pairwise_sqdist_vec(X); print("vec", time.time()-t0)
assert np.allclose(L, V)
print("Day6 OK")
