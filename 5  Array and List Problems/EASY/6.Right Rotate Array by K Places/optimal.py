
"""
Problem: Right Rotate an Array by K Places
LeetCode: 189

Approach: Optimal - Reversal Algorithm

Time Complexity: O(N)
Space Complexity: O(1)

We use three reversals to rotate the array in-place.
"""

from typing import List


class Solution:

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything.
        Modify nums in-place using the reversal algorithm.
        """

        # Helper function to reverse a portion of the array
        def reverse(l: int, r: int) -> None:

            # Continue until both pointers meet
            while l < r:

                # Swap the elements at both positions
                nums[l], nums[r] = nums[r], nums[l]

                # Move left pointer forward
                l += 1

                # Move right pointer backward
                r -= 1

        # Find the length of the array
        n = len(nums)

        # Handle an empty array
        if n == 0:
            return

        # Normalize k because rotations beyond n repeat
        k %= n

        # Step 1: Reverse the last k elements
        reverse(n - k, n - 1)

        # Step 2: Reverse the first n-k elements
        reverse(0, n - k - 1)

        # Step 3: Reverse the entire array
        reverse(0, n - 1)


# Test Case
if __name__ == "__main__":

    nums = [1, 2, 3, 4, 5, 6, 7]
    k = 3

    obj = Solution()
    obj.rotate(nums, k)

    print("Rotated Array:", nums)
    # Output: [5, 6, 7, 1, 2, 3, 4]
