
"""
Problem: Find the Largest Element in an Array
Approach: Brute Force - Sorting

Time Complexity: O(N log N)
Auxiliary Space: O(N) worst case (Python Timsort)
"""

def largestElement(arr, n):

    # Step 1: Sort the array
    arr.sort()

    # Step 2: Return the last element
    return arr[-1]


# Test Case
arr = [1, 8, 7, 56, 90]

result = largestElement(arr, len(arr))

print("Largest Element:", result)
