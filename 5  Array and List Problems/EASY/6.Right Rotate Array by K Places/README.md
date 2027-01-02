# 6. Right Rotate an Array by K Places

**LeetCode Problem:** [189. Rotate Array](https://leetcode.com/problems/rotate-array/)

**Difficulty:** Medium

## 📌 Problem Statement

Given an integer array `nums`, rotate the array to the right by `k` steps, where `k` is a non-negative integer.

A right rotation means:

- The last element moves to the beginning of the array.
- Every other element shifts towards the right.
- The relative order of the elements must be maintained.
- The modification should be performed in-place.

The function must modify the original array without returning a new array.

## 📝 Examples

### Example 1

**Input:**

```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
```

**Output:**

```python
[5, 6, 7, 1, 2, 3, 4]
```

**Explanation:**

After rotating three positions to the right, the last three elements `[5, 6, 7]` move to the beginning.

### Example 2

**Input:**

```python
nums = [-1, -100, 3, 99]
k = 2
```

**Output:**

```python
[3, 99, -1, -100]
```

**Explanation:**

The last two elements `[3, 99]` move to the beginning.

### Example 3: When k is greater than the array length

**Input:**

```python
nums = [10, 20, 30, 40, 50, 60, 70, 80]
k = 10
```

**Explanation:**

The length of the array is 8.

Since k is greater than the array length:

`k = k % n = 10 % 8 = `2

Therefore, we only need to rotate the array twice.

**Output:**

```python
[70, 80, 10, 20, 30, 40, 50, 60]
```

## ⚙️ Constraints

- 1 <= nums.length <= 10^5
- -2^31 <= nums[i] <= 2^31 - 1
- 0 <= k <= 10^5

---

# Approach 1: Brute Force (Using Pop and Insert)

## 💡 Intuition

The simplest approach is to rotate the array one position at a time.

For every rotation:

1. Remove the last element using `pop()`.
2. Insert the removed element at index 0 using `insert(0, last)`.

Repeat these steps for the required number of rotations.

Before performing rotations, calculate the effective number of rotations using the modulo operator.

This avoids unnecessary rotations when k is greater than the array length.

## 🔄 Approach

1. Find the length of the array.
2. Calculate `rotations = k % len(nums)`.
3. Run a loop for the required number of rotations.
4. Remove the last element using `nums.pop()`.
5. Insert it at the first position using `nums.insert(0, last)`.
6. Repeat until all rotations are completed.

## 💻 Code

Implementation: [`brute-force.py`](brute-force.py)

## 🔍 Dry Run

**Input:**

```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
```

Perform three right rotations.

| Rotation | Operation       | Updated Array         |
| -------- | --------------- | --------------------- |
| Initial  | Original array  | [1, 2, 3, 4, 5, 6, 7] |
| 1        | Move 7 to front | [7, 1, 2, 3, 4, 5, 6] |
| 2        | Move 6 to front | [6, 7, 1, 2, 3, 4, 5] |
| 3        | Move 5 to front | [5, 6, 7, 1, 2, 3, 4] |

**Final Answer: [5, 6, 7, 1, 2, 3, 4]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(R × N), where R is the effective number of rotations (`k % N`). In the worst case, this becomes O(N²), because inserting at the beginning requires shifting existing elements.
- **Space Complexity:** O(1) – No additional array is created.

---

# Approach 2: Better (Using Array Slicing)

## 💡 Intuition

Python provides a slicing operation that allows us to extract portions of a list.

Instead of rotating the array one position at a time, we can divide it into two parts:

- The last k elements.
- The first n-k elements.

Then concatenate these two parts in the required order.

This gives us the rotated array.

## 🔄 Approach

1. Find the length of the array using `len(nums)`.
2. Normalize k using `k %= n`.
3. Extract the last k elements using `nums[n-k:]`.
4. Extract the first n-k elements using `nums[:n-k]`.
5. Concatenate both portions.
6. Assign the result to `nums[:]` to modify the original list.

## 💻 Code

Implementation: [`better.py`](better.py)

## 🔍 Dry Run

**Input:**

```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
```

### Step 1: Calculate effective rotations

```python
n = 7
k = 3 % 7
```

Therefore:

```python
k = 3
```

### Step 2: Extract the last k elements

```python
nums[n-k:]
```

Result:

```python
[5, 6, 7]
```

### Step 3: Extract the first n-k elements

```python
nums[:n-k]
```

Result:

```python
[1, 2, 3, 4]
```

### Step 4: Concatenate both parts

```python
[5, 6, 7] + [1, 2, 3, 4]
```

Final array:

```python
[5, 6, 7, 1, 2, 3, 4]
```

**Final Answer: [5, 6, 7, 1, 2, 3, 4]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – Slicing and concatenation process the array elements.
- **Space Complexity:** O(N) – Slicing and concatenation create temporary lists that require additional memory.

**Important:** Although `nums[:]` updates the original list, the temporary lists still require O(N) extra space.

---

# Approach 3: Optimal (Reversal Algorithm)

## 💡 Intuition

We can rotate an array without creating another array by using the reversal technique.

Instead of shifting individual elements, we reverse different portions of the original array.

The approach uses three reversals:

1. Reverse the last k elements.
2. Reverse the first n-k elements.
3. Reverse the entire array.

This moves the last k elements to the beginning while maintaining their original relative order.

## 🔄 Approach

### Step 1: Normalize k

Since k can be greater than the array length, calculate:

`k = k % n`

### Step 2: Reverse the last k elements

```python
reverse(n-k, n-1)
```

### Step 3: Reverse the first n-k elements

```python
reverse(0, n-k-1)
```

### Step 4: Reverse the entire array

```python
reverse(0, n-1)
```

The array is now rotated to the right by k positions.

## 💻 Code

Implementation: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**

```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
```

Initial values:

```python
n = 7
k = 3
```

### Step 1: Reverse the last k elements

```python
reverse(4, 6)
```

Array becomes:

```python
[1, 2, 3, 4, 7, 6, 5]
```

### Step 2: Reverse the first n-k elements

```python
reverse(0, 3)
```

Array becomes:

```python
[4, 3, 2, 1, 7, 6, 5]
```

### Step 3: Reverse the entire array

```python
reverse(0, 6)
```

Final array:

```python
[5, 6, 7, 1, 2, 3, 4]
```

**Final Answer: [5, 6, 7, 1, 2, 3, 4]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – Each reversal traverses only a portion of the array. Three reversals require linear total time.
- **Space Complexity:** O(1) – The array is modified in-place using swaps. Only a constant number of variables are used.

---

# 📊 Complexity Comparison

| Approach    | Technique          | Time Complexity       | Auxiliary Space |
| ----------- | ------------------ | --------------------- | --------------- |
| Brute Force | Pop and Insert     | O(R × N), worst O(N²) | O(1)            |
| Better      | Array Slicing      | O(N)                  | O(N)            |
| Optimal     | Reversal Algorithm | O(N)                  | O(1)            |

## 🎯 What I Learned

- How to rotate an array to the right by k positions.
- Why modulo (`%`) is important when k is greater than the array length.
- How `pop()` and `insert()` work in Python.
- How Python slicing can rearrange an array.
- How the reversal algorithm works.
- How to reverse a portion of an array using two pointers.
- How to modify an array in-place.
- How to reduce auxiliary space from O(N) to O(1).
- How to compare brute-force, better and optimal solutions.

## ⚠️ Important Notes

- Always normalize k using `k % n`.
- The problem requires modifying the original array.
- The LeetCode function does not need to return the rotated array.
- Use `nums[:]` when assigning a sliced result if the original list must be modified.
- The reversal algorithm is the optimal approach when O(1) auxiliary space is required.

## ✅ Problem Status

- [1] Understand the problem statement.
- [2] Implement Brute Force using pop and insert.
- [3] Implement Better using slicing.
- [4] Implement Optimal using reversal.
- [5] Understand modulo operation.
- [6] Understand the three reversal steps.
- [7] Perform all dry runs independently.
- [8] Test edge cases.
- [9] Understand time complexity.
- [10] Understand space complexity.
- [11] Explain all three approaches independently.

## 🚀 Key Takeaway

A problem that looks like repeated shifting can be solved more efficiently using the reversal algorithm.

The best solution is not always the one with the shortest code. It is the one that uses resources efficiently while correctly solving the problem.

**Think logically. Code consistently. Grow beyond limits.**

*Consistency over perfection.*

---

**Language:** Python
**Topic:** Arrays and Lists
**Difficulty:** Medium
**LeetCode:** 189
**Approaches:** Brute Force, Better, Optimal
**Repository:** BeyondTheCode
