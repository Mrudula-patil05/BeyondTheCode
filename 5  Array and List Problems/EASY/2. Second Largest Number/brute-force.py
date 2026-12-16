
"""
Problem: Find Second Largest and Second Smallest Elements

Approach: Brute Force - Sorting

Time Complexity: O(N log N) where N is the number of elements in list
Space Complexity: O(N) worst case (Python Timsort)
"""

# This method works because all elements in the array are unique.

from typing import List


def getSecondOrderElements(n: int, a: List[int]) -> List[int]:

    # Sort the array
    a.sort()

    # Second minimum will be on 1st index
    # Second largest will be on last second index
    return [a[-2], a[1]]


a = [5, 1, 3, 4, 2]
n = len(a)

print(getSecondOrderElements(n, a))