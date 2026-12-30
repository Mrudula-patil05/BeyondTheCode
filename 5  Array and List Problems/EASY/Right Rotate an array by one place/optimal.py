
"""
Problem: Right Rotate an Array by One Place

Approach: Optimal - In-Place Shifting

Time Complexity: O(N)
Space Complexity: O(1)
"""

def rotate_array(nums):

    # Step 1: Find the length of the array
    n = len(nums)

    # Step 2: Handle an empty array
    if n == 0:
        return nums

    # Step 3: Store the last element
    temp = nums[-1]

    # Step 4: Shift elements one position to the right
    for i in range(n - 2, -1, -1):
        nums[i + 1] = nums[i]

    # Step 5: Place the last element at the beginning
    nums[0] = temp

    return nums


# Test Cases
if __name__ == "__main__":

    nums1 = [1, 2, 3, 4, 5]
    nums2 = [10, 20, 30, 40]
    nums3 = [7]
    nums4 = [-1, -2, -3, -4]

    print("Right Rotate Array by One Place")

    print(rotate_array(nums1))  # [5, 1, 2, 3, 4]
    print(rotate_array(nums2))  # [40, 10, 20, 30]
    print(rotate_array(nums3))  # [7]
    print(rotate_array(nums4))  # [-4, -1, -2, -3]
