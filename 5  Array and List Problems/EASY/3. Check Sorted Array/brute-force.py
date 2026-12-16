
"""
Problem: Check if Array is Sorted

Approach: Brute Force

Time Complexity: O(N^2)
Space Complexity: O(1)
"""

def arr_sort(arr):

    n = len(arr)

    for i in range(0, n):
        for j in range(i + 1, n):

            if arr[i] > arr[j]:
                return False

    return True


# Test Cases
arr1 = [10, 20, 30, 40, 50]
arr2 = [90, 80, 100, 70, 40, 30]
arr3 = [1, 2, 2, 5]

print(arr_sort(arr1))  # True
print(arr_sort(arr2))  # False
print(arr_sort(arr3))  # True
