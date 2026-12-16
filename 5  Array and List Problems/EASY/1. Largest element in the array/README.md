# 1. Find the Largest Element in an Array

## 📌 Problem Statement

Given an array of integers, find and return the largest element in the array.

The goal is to find the maximum element without using sorting in the optimal approach.

## 📝 Examples

### Example 1

**Input:**

```python
arr = [1, 8, 7, 56, 90]
```

**Output:**

```text
90
```

**Explanation:**

90 is the largest element in the given array.

### Example 2

**Input:**

```python
arr = [5, 5, 5, 5]
```

**Output:**

```text
5
```

**Explanation:**

All elements are equal, so 5 is the largest element.

### Example 3

**Input:**

```python
arr = [10]
```

**Output:**

```text
10
```

**Explanation:**

The array contains only one element, which is automatically the largest.

## ⚙️ Constraints

- 1 <= arr.size() <= 10^6
- 0 <= arr[i] <= 10^6

---

# Approach 1: Brute Force (Sorting)

## 💡 Intuition

The idea is to sort the array in ascending order.

After sorting, the largest element will be placed at the last index of the array.

We can simply return the last element.

## 🔄 Approach

1. Take the given array.
2. Sort the array in ascending order.
3. Access the last element using `arr[-1]`.
4. Return that element.

## 💻 Code

Check the implementation in: [`brute-force.py`](brute-force.py)

## 🔍 Dry Run

**Input:**

```python
arr = [1, 8, 7, 56, 90]
```

After sorting:

```text
[1, 7, 8, 56, 90]
```

The last element is 90.

**Final Answer: 90**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N log N) – Sorting takes O(N log N) time.
- **Auxiliary Space:** Depends on the sorting algorithm and its implementation.

## ⚠️ Edge Cases

- Array contains only one element.
- All elements are identical.
- Array is already sorted.
- Array is sorted in descending order.

---

# Approach 2: Optimal (Single Pass)

## 💡 Intuition

Instead of sorting the entire array, we can find the largest element by traversing the array only once.

The idea is simple:

Assume the first element is the largest element.

Compare every element with the current largest value.

Whenever we find a bigger element, update the largest variable.

After completing the traversal, the variable will contain the largest element.

## 🔄 Approach

1. Initialize a variable `largest` with the first element of the array.
2. Traverse the array using a loop.
3. Compare each element with `largest`.
4. If the current element is greater, update `largest`.
5. Return the largest element.

## 💻 Code

Check the implementation in: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**

```python
arr = [1, 8, 7, 56, 90]
```

| Step | Current Element | Largest Before | Largest After |
| ---- | --------------: | -------------: | ------------: |
| 1    |               1 |              1 |             1 |
| 2    |               8 |              1 |             8 |
| 3    |               7 |              8 |             8 |
| 4    |              56 |              8 |            56 |
| 5    |              90 |             56 |            90 |

**Final Answer: 90**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – We traverse the array only once.
- **Space Complexity:** O(1) – We use only one extra variable, regardless of the input size.

## ⚠️ Edge Cases

- Array contains only one element.
- All elements are identical.
- Array is already sorted.
- Array is sorted in descending order.
- Array contains negative numbers (the algorithm also works for negative values).

---

# 📊 Complexity Comparison

| Approach              | Time Complexity | Extra Space        |
| --------------------- | --------------- | ------------------ |
| Brute Force (Sorting) | O(N log N)      | Depends on sorting |
| Optimal (Single Pass) | O(N)            | O(1)               |

## 🎯 What I Learned

- How to find the largest element in an array.
- How sorting can be used to solve array problems.
- How to find the maximum element using a single traversal.
- How to compare brute-force and optimal solutions.
- How to analyze time and space complexity.
- Why an optimal solution is important when working with large input sizes.

## ✅ Problem Status

- [x] Understand the problem statement.
- [x] Implement brute-force solution.
- [x] Implement optimal solution.
- [x] Understand time complexity.
- [x] Understand space complexity.
- [x] Perform dry run.
- [x] Test edge cases.

**Key Takeaway:**

Don't just solve the problem. Understand the logic behind it.

*One problem at a time. One improvement at a time. Consistency over perfection. 🚀*

---

**Language:** Python
**Topic:** Arrays and Lists
**Difficulty:** Easy
**Repository:** BeyondTheCode
