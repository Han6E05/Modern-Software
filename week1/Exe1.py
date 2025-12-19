# Day 1 — Sum of elements at even indices (fundamentals)
#
# Goal: write sum_even_indices(arr) without using built-in sum() or slicing (arr[::2]) — use a loop only.
# Difficulty: Easy — 15–30 min
#
# Problem: given a list of ints/floats, return the sum of elements at indices 0,2,4,....
#
# Constraints: handle empty lists and negative numbers.

def sum_even_indices(arr):
    # TODO: implement
    return sum(arr[::2])


assert sum_even_indices([]) == 0
assert sum_even_indices([1,2,3,4,5]) == 1+3+5
assert sum_even_indices([-1, 10, -3]) == -1 + -3
print("Day1 OK")