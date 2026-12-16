# 3. Check if Array is Sorted

## 📌 Problem Statement

Given an array `arr[]`, check whether it is sorted in **non-decreasing order**.

Return `True` if the array is sorted; otherwise, return `False`.

**Non-decreasing order** means every element must be smaller than or equal to the next element.

For example:

`[1, 2, 2, 5]` is sorted because every element is less than or equal to the next element.

## 📝 Examples

### Example 1

**Input:**
```python
arr = [10, 20, 30, 40, 50]
```

**Output:**
```python
True
```

**Explanation:**

The given array is sorted in non-decreasing order.

### Example 2

**Input:**
```python
arr = [90, 80, 100, 70, 40, 30]
```

**Output:**
```python
False
```

**Explanation:**

The array is not sorted because 90 is greater than 80.

### Example 3

**Input:**
```python
arr = [1, 2, 2, 5]
```

**Output:**
```python
True
```

**Explanation:**

Duplicate elements are allowed in non-decreasing order.

### Example 4

**Input:**
```python
arr = [7]
```

**Output:**
```python
True
```

**Explanation:**

An array containing only one element is sorted.

## ⚙️ Constraints

- 1 <= arr.size() <= 10^6
- -10^9 <= arr[i] <= 10^9

---

# Approach 1: Brute Force (Nested Loops)

## 💡 Intuition

The idea is to compare every element with all the elements that come after it.

If we find any element that is greater than a later element, the array cannot be sorted in non-decreasing order.

If no such pair is found, the array is sorted.

## 🔄 Approach

1. Find the length of the array using `len(arr)`.
2. Use an outer loop to select each element.
3. Use an inner loop to compare the selected element with all the elements after it.
4. Check whether `arr[i] > arr[j]`.
5. If the condition is true, return `False`.
6. If all comparisons are completed without finding a violation, return `True`.

## 💻 Code

Implementation: [`brute-force.py`](brute-force.py)

## 🔍 Dry Run

**Input:**
```python
arr = [3, 5, 2]
```

| i | j | Comparison | Result |
|---|---|---|---|
| 0 | 1 | 3 > 5 | False |
| 0 | 2 | 3 > 2 | True |

The condition is satisfied at `arr[0] > arr[2]`.

Therefore, the function immediately returns `False`.

**Final Answer: False**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N²) – Two nested loops compare elements. In the worst case, the algorithm performs approximately N(N-1)/2 comparisons.
- **Space Complexity:** O(1) – Only loop variables are used. No additional data structure is created.

---

# Approach 2: Optimal (Adjacent Element Comparison)

## 💡 Intuition

Instead of comparing every element with all the following elements, we can simply compare adjacent elements.

The idea is to check whether every element is smaller than or equal to the next element.

If we find any element that is greater than its next element, the array is not sorted.

We can immediately return `False`.

If the complete traversal finishes without finding a violation, return `True`.

## 🔄 Approach

1. Find the length of the array.
2. Traverse the array from index 0 to the second-last index.
3. Compare the current element with the next element.
4. If `arr[i] > arr[i + 1]`, return `False`.
5. If all adjacent elements are in the correct order, return `True`.

## 💻 Code

Implementation: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**
```python
arr = [3, 5, 5, 2, 6]
```

| i | Comparison | Result |
|---|---|---|
| 0 | 3 <= 5 | Correct |
| 1 | 5 <= 5 | Correct |
| 2 | 5 <= 2 | False – Violation found |

As soon as the condition `arr[i] > arr[i + 1]` becomes true, the function returns `False`.

**Final Answer: False**

### Another Example

**Input:**
```python
arr = [1, 2, 2, 5]
```

| i | Comparison | Result |
|---|---|---|
| 0 | 1 <= 2 | Correct |
| 1 | 2 <= 2 | Correct |
| 2 | 2 <= 5 | Correct |

No violation is found.

**Final Answer: True**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – We traverse the array only once. In the best case, the algorithm can stop at the first violation.
- **Space Complexity:** O(1) – Only a loop variable is used. No extra data structure is required.

---

# 📊 Complexity Comparison

| Approach | Technique | Time Complexity | Space Complexity |
|---|---|---|---|
| Brute Force | Nested Loops | O(N²) | O(1) |
| Optimal | Adjacent Comparison | O(N) | O(1) |

## 🎯 What I Learned

- What non-decreasing order means.
- How to check whether an array is sorted.
- How to compare every element with the elements after it.
- How nested loops work in array problems.
- How adjacent element comparison works.
- Why duplicate elements are allowed in non-decreasing order.
- How early stopping improves execution.
- How to optimize a nested-loop solution into a single-pass solution.
- How to analyze time and space complexity.

## ⚠️ Important Notes

- Use `>` instead of `>=` because duplicate elements are allowed.
- Use `range(len(arr) - 1)` in the optimal solution because the last element has no next element.
- The optimal approach can stop immediately when it finds an out-of-order adjacent pair.
- Both solutions return Boolean values: `True` or `False`.

## ✅ Problem Status

- [x] Understand the problem statement.
- [x] Implement brute-force solution.
- [x] Implement optimal solution.
- [x] Understand nested loops.
- [x] Understand adjacent comparison.
- [x] Understand time complexity.
- [x] Understand space complexity.
- [ ] Practice additional test cases.
- [ ] Explain both approaches independently.

## 🚀 Key Takeaway

Sometimes the simplest observation leads to the most efficient solution.

Instead of comparing every pair of elements, checking adjacent elements is enough to determine whether an array is sorted.

**Think logically. Code consistently. Grow beyond limits.**

*Consistency over perfection.*

---

**Language:** Python  
**Topic:** Arrays and Lists  
**Difficulty:** Easy  
**Approaches:** Brute Force, Optimal  
**Repository:** BeyondTheCode