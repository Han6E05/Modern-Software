# Day 2 — Two-sum (hashmap) with indices
#
# Goal: implement two_sum(nums, target) returning any pair indices (i, j) where nums[i] + nums[j] == target. O(n) expected.
# Difficulty: Easy — 30–45 min
#
# Problem: return tuple of indices (i, j), i != j. If none, return None.

def two_sum(nums, target):
    for i, num in enumerate(nums):
        if target - num in nums and i != nums.index(target - num):
            return (i, nums.index(target - num))

assert two_sum([2,7,11,15], 9) in [(0,1),(1,0)]
assert two_sum([3,2,4], 6) in [(1,2),(2,1)]
assert two_sum([1,2,3], 7) is None
print("Day2 OK")