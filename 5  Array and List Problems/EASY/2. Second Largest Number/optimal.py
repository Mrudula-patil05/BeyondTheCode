
"""
Problem: Find Second Largest and Second Smallest Elements

Approach: Optimal - Single Pass

We are using only 1 loop.

Time Complexity: O(N)
Space Complexity: O(1)
"""

# In the previous solution, we tried using 2 FOR loops.
# Can we solve this using a single FOR loop?

from typing import List


def getSecondOrderElements(n: int, a: List[int]) -> List[int]:

    small = float("inf")

    second_small = float("inf")

    large = float("-inf")
    
    second_large = float("-inf")

    for i in range(0, len(a)):

        if a[i] < small:
            second_small = small
            small = a[i]

        elif a[i] < second_small and a[i] != small:
            second_small = a[i]

        if a[i] > large:
            second_large = large
            large = a[i]

        elif a[i] > second_large and a[i] != large:
            second_large = a[i]

    return [second_large, second_small]


a = [5, 1, 3, 4, 2]
n = len(a)

print(getSecondOrderElements(n, a))