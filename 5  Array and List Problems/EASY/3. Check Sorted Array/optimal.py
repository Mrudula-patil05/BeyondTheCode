
"""
Problem: Check if Array is Sorted

Approach: Optimal - Adjacent Comparison

Time Complexity: O(N)
Space Complexity: O(1)
"""

from typing import List


def isSorted(n: int, a: List[int]) -> bool:

    # Traverse the array and compare adjacent elements
    for i in range(0, len(a) - 1):

        # Check whether the current element is greater
        # than the next element
        if a[i] > a[i + 1]:
            return False

    # If no violation is found, the array is sorted
    return True


# Test Cases
arr1 = [10, 20, 30, 40, 50]
arr2 = [90, 80, 100, 70, 40, 30]
arr3 = [1, 2, 2, 5]
arr4 = [7]

print(isSorted(len(arr1), arr1))  # True
print(isSorted(len(arr2), arr2))  # False
print(isSorted(len(arr3), arr3))  # True
print(isSorted(len(arr4), arr4))  # True
