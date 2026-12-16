
"""
Problem: Find the Largest Element in an Array

Approach: Optimal - Single Pass

Time Complexity: O(N)
Space Complexity: O(1)
"""

def largestElement(arr: list[int], n: int) -> int:

    # Step 1: Initialize the first element as maximum
    max_num = arr[0]

    # Step 2: Traverse the array
    for num in arr:

        # Step 3: Compare current element with maximum
        if num > max_num:
            max_num = num

    # Step 4: Return the largest element
    return max_num


# Test Cases
if __name__ == "__main__":

    arr1 = [1, 8, 7, 56, 90]
    arr2 = [5, 5, 5, 5]
    arr3 = [10]
    arr4 = [-15, -3, -25, -8, -10]

    print("Optimal Solution – Largest Element")

    print("Test Case 1:", largestElement(arr1, len(arr1)))  # 90
    print("Test Case 2:", largestElement(arr2, len(arr2)))  # 5
    print("Test Case 3:", largestElement(arr3, len(arr3)))  # 10
    print("Test Case 4:", largestElement(arr4, len(arr4)))  # -3
