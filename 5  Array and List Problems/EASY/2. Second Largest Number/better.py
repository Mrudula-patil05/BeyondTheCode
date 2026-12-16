
"""
Problem: Find Second Largest and Second Smallest Elements

Approach: Better - Two Passes

We are using 2 for loops:
O(N) + O(N) = O(2N) = O(N)

Time Complexity: O(N)
Space Complexity: O(1)
"""

# In the previous solution, we were sorting the array.
# Let's solve it without sorting the array.

from typing import List


def getSecondOrderElements(n: int, a: List[int]) -> List[int]:

    small = float("inf")

    second_small = float("inf")

    large = float("-inf")

    second_large = float("-inf")

    # Find the smallest and largest number
    for i in range(0, len(a)):
        small = min(small, a[i])
        large = max(large, a[i])

    # Now find the second smallest and second largest
    for i in range(0, len(a)):
        if a[i] < second_small and a[i] != small:
            second_small = a[i]

        if a[i] > second_large and a[i] != large:
            second_large = a[i]

    return [second_large, second_small]

a = [5, 1, 3, 4, 2]
n = len(a)

print(getSecondOrderElements(n, a))