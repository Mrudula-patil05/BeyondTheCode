
"""
Problem: Right Rotate an Array by K Places
LeetCode: 189

Approach: Better - Array Slicing

Time Complexity: O(N)
Space Complexity: O(N)

Slicing creates temporary lists, which require extra memory.
"""

from typing import List


class Solution:

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything.
        Modify nums in-place using slicing.
        """

        # Find the length of the array
        n = len(nums)

        # Handle an empty array
        if n == 0:
            return

        # Normalize k to avoid unnecessary rotations
        k %= n

        # Take the last k elements and move them to the front
        nums[:] = nums[n - k:] + nums[:n - k]


# Test Case
if __name__ == "__main__":

    nums = [1, 2, 3, 4, 5, 6, 7]
    k = 3

    obj = Solution()
    obj.rotate(nums, k)

    print("Rotated Array:", nums)
    # Output: [5, 6, 7, 1, 2, 3, 4]
