
"""
Problem: Remove Duplicates from Sorted Array
LeetCode: 26

Approach: Brute Force - Dictionary

Time Complexity: O(N) average
Space Complexity: O(N) worst case

We use a dictionary to store unique elements.
Then copy those unique elements back into the original array.
"""

from typing import List


class Solution:

    def removeDuplicates(self, nums: List[int]) -> int:

        # Step 1: Create a dictionary to store unique elements
        my_dict = {}

        # Step 2: Insert all elements into the dictionary
        # Dictionary keys automatically remove duplicates
        for num in nums:
            my_dict[num] = 0

        # Step 3: Initialize the index for updating the array
        j = 0

        # Step 4: Copy unique dictionary keys into the original array
        # Dictionary preserves insertion order in modern Python
        for num in my_dict:
            nums[j] = num
            j += 1

        # Step 5: Return the number of unique elements
        return j


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
# Create an object
obj = Solution()

# Call the function
result = obj.removeDuplicates(nums)

print(result)