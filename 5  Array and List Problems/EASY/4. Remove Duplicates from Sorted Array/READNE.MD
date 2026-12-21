# 4. Remove Duplicates from Sorted Array

**LeetCode Problem:** [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

**Difficulty:** Easy

## 📌 Problem Statement

You are given an integer array `nums` sorted in non-decreasing order.

Your task is to remove duplicates from the array in-place so that every unique element appears exactly once.

The unique elements must remain in their original sorted order.

Return `k`, the number of unique elements.

The first `k` elements of the original array must contain the unique elements. The remaining elements can have any value and are ignored.

## 📝 Examples

### Example 1

**Input:**
```python
nums = [1, 1, 2]
```

**Output:**
```python
k = 2
nums = [1, 2, _]
```

**Explanation:**

The unique elements are 1 and 2.

Therefore, the number of unique elements is 2.

### Example 2

**Input:**
```python
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
```

**Output:**
```python
k = 5
nums = [0, 1, 2, 3, 4, _, _, _, _, _]
```

**Explanation:**

The unique elements are 0, 1, 2, 3 and 4.

Therefore, the number of unique elements is 5.

## ⚙️ Constraints

- 1 <= nums.length <= 3 * 10^4
- -100 <= nums[i] <= 100
- nums is sorted in non-decreasing order.

---

# Approach 1: Brute Force (Dictionary)

## 💡 Intuition

The idea is to use a dictionary to store only the unique elements from the array.

Dictionary keys are unique, so inserting duplicate elements will not create additional keys.

After storing the unique elements, we copy them back into the original array.

Finally, we return the number of unique elements.

## 🔄 Approach

1. Create an empty dictionary.
2. Traverse the original array.
3. Insert every element as a dictionary key.
4. Initialize a pointer `j` at index 0.
5. Traverse the dictionary keys.
6. Copy each unique element into `nums[j]`.
7. Increment `j` after every insertion.
8. Return `j`.

## 💻 Code

Implementation: [`brute-force.py`](brute-force.py)

## 🔍 Dry Run

**Input:**
```python
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
```

### Step 1: Create a dictionary

After inserting all elements:

```python
my_dict = {
    0: 0,
    1: 0,
    2: 0,
    3: 0,
    4: 0
}
```

Only unique keys are stored.

### Step 2: Copy unique elements into the original array

| Element | Index (j) | Updated Array Prefix |
|---|---:|---|
| 0 | 0 | [0] |
| 1 | 1 | [0, 1] |
| 2 | 2 | [0, 1, 2] |
| 3 | 3 | [0, 1, 2, 3] |
| 4 | 4 | [0, 1, 2, 3, 4] |

Final array:

```python
[0, 1, 2, 3, 4, 2, 2, 3, 3, 4]
```

**Return Value: 5**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) average – One traversal creates the dictionary and another traversal copies the unique elements back.
- **Auxiliary Space:** O(K), where K is the number of unique elements. In the worst case, O(N).

**Note:** This approach uses extra memory and does not satisfy the strict O(1) auxiliary-space requirement.

---

# Approach 2: Optimal (Two Pointers)

## 💡 Intuition

Instead of using a dictionary, we can solve this problem using two pointers.

Since the array is already sorted, duplicate elements will always appear next to each other.

We use two pointers:

- `i` – Tracks the last position of the unique elements.
- `j` – Traverses the array to find new unique elements.

Whenever `nums[j]` is different from `nums[i]`, we have found a new unique element.

We move `i` forward and place that unique element in its correct position.

This way, we remove duplicates without using any extra data structure.

## 🔄 Approach

1. Handle an empty array by returning 0.
2. Initialize `i = 0`.
3. Initialize `j = 1`.
4. Traverse the array while `j` is less than the array length.
5. Compare `nums[j]` with `nums[i]`.
6. If both elements are equal, move `j` forward.
7. If they are different:
   - Increment `i`.
   - Swap `nums[j]` and `nums[i]`.
8. Increment `j`.
9. Return `i + 1`.

## 💻 Code

Implementation: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**
```python
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
```

Initial values:

```python
i = 0
j = 1
```

| Step | i | j | Comparison | Action |
|---|---:|---:|---|---|
| 1 | 0 | 1 | 0 == 0 | Duplicate, skip |
| 2 | 0 | 2 | 1 != 0 | Move unique 1 |
| 3 | 1 | 3 | 1 == 1 | Duplicate, skip |
| 4 | 1 | 4 | 1 == 1 | Duplicate, skip |
| 5 | 1 | 5 | 2 != 1 | Move unique 2 |
| 6 | 2 | 6 | 2 == 2 | Duplicate, skip |
| 7 | 2 | 7 | 3 != 2 | Move unique 3 |
| 8 | 3 | 8 | 3 == 3 | Duplicate, skip |
| 9 | 3 | 9 | 4 != 3 | Move unique 4 |

Final array:

```python
[0, 1, 2, 3, 4, 2, 2, 3, 3, 4]
```

The first five elements contain the unique values.

**Return Value: 5**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – The array is traversed only once using the `j` pointer.
- **Space Complexity:** O(1) – Only two pointers are used. No additional data structure is created.

---

# 📊 Complexity Comparison

| Approach | Technique | Time Complexity | Auxiliary Space |
|---|---|---|---|
| Brute Force | Dictionary | O(N) average | O(N) worst case |
| Optimal | Two Pointers | O(N) | O(1) |

## 🎯 What I Learned

- How dictionaries can store unique elements.
- How duplicate keys are handled in Python dictionaries.
- How to modify an array in-place.
- How the two-pointer technique works.
- How to maintain unique elements at the beginning of an array.
- Why sorted arrays make duplicate removal easier.
- How to reduce extra memory usage from O(N) to O(1).
- How to analyze time and space complexity.

## ⚠️ Important Notes

- The input array is already sorted.
- Duplicate elements appear next to each other.
- Only the first `k` elements are checked by the LeetCode custom judge.
- The original array length does not need to be changed.
- The optimal solution must use O(1) auxiliary space.

## ✅ Problem Status

- [x] Understand the problem statement.
- [x] Implement brute-force solution.
- [x] Implement optimal solution.
- [x] Understand dictionary-based duplicate removal.
- [x] Understand the two-pointer technique.
- [x] Analyze time complexity.
- [x] Analyze space complexity.
- [ ] Test additional edge cases.
- [ ] Explain both approaches independently.

## 🚀 Key Takeaway

A sorted array gives us an important advantage: duplicates are always adjacent.

By using two pointers, we can remove duplicates in-place without creating another data structure.

**Think logically. Code consistently. Grow beyond limits.**

*Consistency over perfection.*

---

**Language:** Python  
**Topic:** Arrays and Lists  
**Difficulty:** Easy  
**LeetCode:** 26  
**Approaches:** Brute Force, Optimal  
**Repository:** BeyondTheCode