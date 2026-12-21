
"""
Problem: Remove Duplicates from Sorted Array
LeetCode: 26

Approach: Optimal - Two Pointers

Time Complexity: O(N)
Space Complexity: O(1)

We use two pointers:
i = Tracks the last unique element.
j = Traverses the array to find new unique elements.

The changes are made directly in the original array.
"""

from typing import List


class Solution:

    def removeDuplicates(self, nums: List[int]) -> int:

        # Handle an empty array
        if not nums:
            return 0

        # Step 1: Initialize two pointers
        i = 0
        j = i + 1

        # Step 2: Traverse the array using j
        while j < len(nums):

            # Step 3: Check whether the current element is unique
            if nums[j] != nums[i]:

                # Move i to the next position for a unique element
                i += 1

                # Place the new unique element in the correct position
                nums[j], nums[i] = nums[i], nums[j]

            # Move j to check the next element
            j += 1

        # Step 4: Return the number of unique elements
        return i + 1


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

obj = Solution()

result = obj.removeDuplicates(nums)

print(result)