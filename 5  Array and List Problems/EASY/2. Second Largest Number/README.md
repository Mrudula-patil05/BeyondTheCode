# 2. Second Largest and Second Smallest Elements

## 📌 Problem Statement

You are given an array `a` of `n` unique non-negative integers.

Find the second largest and second smallest elements from the array.

Return both elements as another array of size 2 in the following order:

`[secondLargest, secondSmallest]`

## 📝 Examples

### Example 1

**Input:**
```python
n = 5
a = [1, 2, 3, 4, 5]
```

**Output:**
```python
[4, 2]
```

**Explanation:**
- Second largest element = 4
- Second smallest element = 2

### Example 2

**Input:**
```python
n = 4
a = [3, 4, 5, 2]
```

**Output:**
```python
[4, 3]
```

**Explanation:**
- Second largest element = 4
- Second smallest element = 3

### Example 3

**Input:**
```python
n = 5
a = [4, 5, 3, 6, 7]
```

**Output:**
```python
[6, 4]
```

**Explanation:**
- Second largest element = 6
- Second smallest element = 4

### Example 4

**Input:**
```python
n = 2
a = [9, 7]
```

**Output:**
```python
[7, 9]
```

**Explanation:**

The array contains only two elements. Therefore:
- Second largest = 7
- Second smallest = 9

## ⚙️ Constraints

- 2 <= n <= 10^5
- 0 <= a[i] <= 10^9
- All array elements are unique.

---

# Approach 1: Brute Force (Sorting)

## 💡 Intuition

The simplest approach is to sort the array in ascending order.

After sorting:
- The second largest element will be at the second-last position.
- The second smallest element will be at the second position.

We can access these elements using negative and positive indexing.

## 🔄 Approach

1. Sort the array in ascending order.
2. Access the second-last element using `a[-2]`.
3. Access the second element using `a[1]`.
4. Return both elements as `[a[-2], a[1]]`.

## 💻 Code

Implementation: [`brute-force.py`](brute-force.py)

## 🔍 Dry Run

**Input:**
```python
a = [5, 1, 3, 4, 2]
```

After sorting:

```python
[1, 2, 3, 4, 5]
```

| Index | Element |
|---|---:|
| 0 | 1 |
| 1 | 2 |
| 2 | 3 |
| 3 | 4 |
| 4 | 5 |

- `a[-2]` = 4 → Second largest
- `a[1]` = 2 → Second smallest

**Final Answer: [4, 2]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N log N) – Sorting takes O(N log N) time.
- **Auxiliary Space:** O(N) worst case for Python's built-in sorting algorithm.

**Note:** `a.sort()` modifies the original array.

---

# Approach 2: Better (Two Passes)

## 💡 Intuition

Instead of sorting the entire array, we can find the second largest and second smallest elements using two traversals.

**Pass 1:** Find the smallest and largest elements.

**Pass 2:** Find:
- The smallest element greater than the absolute smallest.
- The largest element smaller than the absolute largest.

## 🔄 Approach

### Pass 1: Find the smallest and largest elements

1. Initialize `small` with positive infinity.
2. Initialize `large` with negative infinity.
3. Traverse the array.
4. Update the smallest and largest values.

### Pass 2: Find the second smallest and second largest elements

1. Initialize `second_small` with positive infinity.
2. Initialize `second_large` with negative infinity.
3. Traverse the array again.
4. Find the smallest element that is not equal to `small`.
5. Find the largest element that is not equal to `large`.
6. Return `[second_large, second_small]`.

## 💻 Code

Implementation: [`better.py`](better.py)

## 🔍 Dry Run

**Input:**
```python
a = [5, 1, 3, 4, 2]
```

### Pass 1: Find smallest and largest

| Element | Smallest | Largest |
|---|---:|---:|
| 5 | 5 | 5 |
| 1 | 1 | 5 |
| 3 | 1 | 5 |
| 4 | 1 | 5 |
| 2 | 1 | 5 |

After Pass 1:

- Smallest = 1
- Largest = 5

### Pass 2: Find second smallest and second largest

| Element | Second Smallest | Second Largest |
|---|---:|---:|
| 5 | 5 | -Infinity |
| 1 | 5 | -Infinity |
| 3 | 3 | 3 |
| 4 | 3 | 4 |
| 2 | 2 | 4 |

Final values:

- Second largest = 4
- Second smallest = 2

**Final Answer: [4, 2]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) + O(N) = O(2N), simplified to O(N).
- **Space Complexity:** O(1) – Only a constant number of variables are used.

---

# Approach 3: Optimal (Single Pass)

## 💡 Intuition

Can we find both the second largest and second smallest elements by traversing the array only once?

Yes!

We maintain four variables:

### For the smallest elements

- `small`: Stores the smallest element.
- `second_small`: Stores the second smallest element.

### For the largest elements

- `large`: Stores the largest element.
- `second_large`: Stores the second largest element.

Whenever we find a new smallest or largest element, we update the corresponding second value before replacing the current smallest or largest.

## 🔄 Approach

1. Initialize `small` and `second_small` with positive infinity.
2. Initialize `large` and `second_large` with negative infinity.
3. Traverse the array only once.
4. For every element:
   - Check whether it is smaller than `small`.
   - If yes, move the previous `small` into `second_small`.
   - Otherwise, check whether it is a new `second_small`.
   - Similarly, check and update `large` and `second_large`.
5. Return `[second_large, second_small]`.

## 💻 Code

Implementation: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**
```python
a = [5, 1, 3, 4, 2]
```

Initial values:

```python
small = float("inf")
second_small = float("inf")

large = float("-inf")
second_large = float("-inf")
```

| Element | Small | Second Small | Large | Second Large |
|---|---:|---:|---:|---:|
| 5 | 5 | Infinity | 5 | -Infinity |
| 1 | 1 | 5 | 5 | 1 |
| 3 | 1 | 3 | 5 | 3 |
| 4 | 1 | 3 | 5 | 4 |
| 2 | 1 | 2 | 5 | 4 |

Final values:

- Second largest = 4
- Second smallest = 2

**Final Answer: [4, 2]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – The array is traversed only once.
- **Space Complexity:** O(1) – Only four extra variables are maintained.

---

# 📊 Complexity Comparison

| Approach | Traversals | Time Complexity | Auxiliary Space |
|---|---:|---|---|
| Brute Force (Sorting) | Sorting | O(N log N) | O(N) worst case |
| Better (Two Passes) | 2 | O(N) | O(1) |
| Optimal (Single Pass) | 1 | O(N) | O(1) |

## 🎯 What I Learned

- How to find the second largest element.
- How to find the second smallest element.
- How sorting can solve array problems.
- How to find the required elements without sorting.
- How to use positive and negative infinity as initial values.
- How to update the largest and second largest values.
- How to update the smallest and second smallest values.
- How to improve a two-pass solution to a single-pass solution.
- How to analyze time and space complexity.

## ✅ Problem Status

- [x] Understand the problem statement.
- [x] Implement brute-force solution.
- [x] Implement better solution.
- [x] Implement optimal solution.
- [x] Review all three approaches.
- [ ] Run all test cases independently.
- [ ] Explain all three approaches without referring to notes.

## 🚀 Key Takeaway

A good problem solver doesn't stop after finding a working solution. They explore how to make it more efficient.

**Think logically. Code consistently. Grow beyond limits.**

*Consistency over perfection.*

---

**Language:** Python  
**Topic:** Arrays and Lists  
**Difficulty:** Easy  
**Approaches:** Brute Force, Better, Optimal  
**Repository:** BeyondTheCode