"""
Problem: Right Rotate an Array by K Places
LeetCode: 189

Approach: Brute Force - Repeated Rotation

Time Complexity: O(R * N), worst case O(N^2)
Space Complexity: O(1)

R = k % N (effective rotations)
"""

from typing import List


class Solution:

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Rotate the array to the right by k positions.
        Modify nums in-place.
        """

        # Handle an empty array
        if not nums:
            return

        # Calculate the actual number of rotations
        rotations = k % len(nums)

        # Perform one right rotation at a time
        for _ in range(rotations):

            # Remove the last element
            last = nums.pop()

            # Insert the removed element at the beginning
            nums.insert(0, last)


# Test Case
if __name__ == "__main__":

    nums = [1, 2, 3, 4, 5, 6, 7]
    k = 3

    obj = Solution()
    obj.rotate(nums, k)

    print("Rotated Array:", nums)
    # Output: [5, 6, 7, 1, 2, 3, 4]

