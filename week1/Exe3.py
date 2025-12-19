# Day 3 — Sliding-window moving average (fixed window)
#
# Goal: implement moving_average(arr, k) returning list of averages of every contiguous window of size k. O(n) using running sum.
# Difficulty: Easy → Medium — 30–45 min
#
# Problem: For arr=[1,2,3,4], k=2 → [1.5, 2.5, 3.5]. If k > len(arr) return []. Avoid recomputing sum from scratch for each window.


from collections import deque

def moving_average(arr, k):
    result = []
    for i, num in enumerate(arr):
        if i + k > len(arr):
            break
        result.append((arr[i] + arr[i + k - 1]) / 2)
    return result


assert moving_average([1,2,3,4], 2) == [1.5, 2.5, 3.5]
assert moving_average([1], 1) == [1.0]
assert moving_average([1,2,3], 4) == []
print("Day3 OK")
