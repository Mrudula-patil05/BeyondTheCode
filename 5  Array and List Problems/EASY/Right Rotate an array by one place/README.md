# 5. Right Rotate an Array by One Place

## 📌 Problem Statement

Given an array of integers `nums`, rotate the array to the right by one position.

A right rotation means:

- The last element moves to the first position.
- Every other element moves one position to the right.
- The relative order of the elements must remain unchanged.

The modification must be performed **in-place**, without using another array.

## 📝 Examples

### Example 1

**Input:**
```python
nums = [1, 2, 3, 4, 5]
```

**Output:**
```python
[5, 1, 2, 3, 4]
```

**Explanation:**

The last element, 5, moves to the first position. All other elements shift one position to the right.

### Example 2

**Input:**
```python
nums = [10, 20, 30, 40]
```

**Output:**
```python
[40, 10, 20, 30]
```

**Explanation:**

The last element, 40, moves to the beginning of the array.

### Example 3

**Input:**
```python
nums = [7]
```

**Output:**
```python
[7]
```

**Explanation:**

An array containing only one element remains unchanged after rotation.

### Example 4

**Input:**
```python
nums = [-1, -2, -3, -4]
```

**Output:**
```python
[-4, -1, -2, -3]
```

**Explanation:**

The last element, -4, moves to the first position.

## ⚙️ Constraints

- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

---

# Approach: Optimal (In-Place Shifting)

## 💡 Intuition

We need to move the last element of the array to the first position.

Instead of creating another array, we can modify the original array directly.

The idea is to:

1. Store the last element in a temporary variable.
2. Shift all the remaining elements one position to the right.
3. Place the stored element at index 0.

We traverse the array backwards so that we don't overwrite elements before moving them.

## 🔄 Approach

1. Find the length of the array using `len(nums)`.
2. Store the last element in a variable called `temp`.
3. Start a loop from `n - 2` and move backwards until index 0.
4. Move each element one position to the right using `nums[i + 1] = nums[i]`.
5. Place the stored last element at the first position using `nums[0] = temp`.

## 💻 Code

Implementation: [`optimal.py`](optimal.py)

## 🔍 Dry Run

**Input:**
```python
nums = [1, 2, 3, 4, 5]
```

### Step 1: Store the last element

```python
temp = nums[-1]
```

Now:

```python
temp = 5
```

### Step 2: Shift elements to the right

| Iteration | i | Assignment | Updated Array |
|---|---:|---|---|
| 1 | 3 | nums[4] = nums[3] | [1, 2, 3, 4, 4] |
| 2 | 2 | nums[3] = nums[2] | [1, 2, 3, 3, 4] |
| 3 | 1 | nums[2] = nums[1] | [1, 2, 2, 3, 4] |
| 4 | 0 | nums[1] = nums[0] | [1, 1, 2, 3, 4] |

### Step 3: Place the last element at the beginning

```python
nums[0] = temp
```

Final array:

```python
[5, 1, 2, 3, 4]
```

**Final Answer: [5, 1, 2, 3, 4]**

## ⏱️ Complexity Analysis

- **Time Complexity:** O(N) – We traverse the array once to shift all elements.
- **Space Complexity:** O(1) – We use only one temporary variable. No additional array is created.

## ⚠️ Important Notes

- We use `nums[-1]` to access the last element.
- We traverse backwards to avoid overwriting elements.
- `range(n - 2, -1, -1)` starts from the second-last index and ends at index 0.
- The operation modifies the original array.
- The last element must be stored before shifting begins.

## ✅ Problem Status

- [ ] Understand the problem statement.
- [ ] Implement the optimal solution.
- [ ] Understand why the last element is stored in a temporary variable.
- [ ] Understand reverse traversal.
- [ ] Perform the dry run independently.
- [ ] Test edge cases.
- [ ] Understand time complexity.
- [ ] Understand space complexity.
- [ ] Explain the solution independently.

## 🚀 Key Takeaway

When shifting elements inside an array, the direction of traversal matters.

For right shifting, traverse backwards to avoid overwriting values that you still need.

**Think logically. Code consistently. Grow beyond limits.**

*Consistency over perfection.*

---

**Language:** Python  
**Topic:** Arrays and Lists  
**Difficulty:** Easy  
**Approach:** Optimal – In-Place Shifting  
**Repository:** BeyondTheCode