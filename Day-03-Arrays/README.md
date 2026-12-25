# Day 03 – 2D Arrays / Matrix 🐍

## 📚 Topics Covered

1. Introduction to 2D Arrays
2. Rows and Columns
3. Matrix Traversal
4. Nested Loops
5. Row-wise Operations
6. Column-wise Operations
7. Diagonal Elements
8. Matrix Transformation
9. Matrix Transpose
10. Spiral Traversal

## 🧠 Concept Notes

### 1. What is a 2D Array?

- A 2D array is a collection of elements arranged in rows and columns.
- In Python, we commonly represent a 2D array using a nested list.
- Each element can be accessed using two indexes: row index and column index.

Example:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][1])  # Output: 2
```

### 2. Matrix Traversal

- Visiting every element in a matrix using nested loops.
- The outer loop iterates through rows.
- The inner loop iterates through columns.

### 3. Row-wise and Column-wise Operations

- Row-wise operations process elements one row at a time.
- Column-wise operations process elements one column at a time.
- Useful for calculating row sums, column sums and finding maximum values.

### 4. Diagonal Elements

- Primary diagonal: Elements where row index equals column index.
- Secondary diagonal: Elements where row index + column index equals n - 1 (for a square matrix).

### 5. Matrix Transpose

- Converts rows into columns and columns into rows.
- Example: A 2 × 3 matrix becomes a 3 × 2 matrix.

### 6. Spiral Traversal

- Visits matrix elements in spiral order.
- Uses four boundaries: `top`, `bottom`, `left`, and `right`.
- Updates boundaries after traversing each direction.

## 💻 Basic Practice Problems

1. Print a matrix row by row.
2. Print a matrix column by column.
3. Find the sum of each row.
4. Find the sum of each column.
5. Calculate the primary diagonal sum.
6. Find the transpose of a matrix.
7. Find the largest element in a matrix.

## 💻 LeetCode Problems Solved

| No. | Problem                                                                                 | Difficulty |
| --- | --------------------------------------------------------------------------------------- | ---------- |
| 9   | [1672. Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | Easy       |
| 10  | [1572. Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/)         | Easy       |
| 11  | [566. Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/)            | Easy       |
| 12  | [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)                       | Medium     |

## ⏱️ Complexity Analysis

| Problem                 | Time Complexity | Space Complexity |
| ----------------------- | --------------- | ---------------- |
| Richest Customer Wealth | O(m × n)        | O(1)             |
| Matrix Diagonal Sum     | O(n)            | O(1)             |
| Reshape the Matrix      | O(m × n)        | O(m × n)         |
| Spiral Matrix           | O(m × n)        | O(m × n)         |

_Note: Complexity assumes a new result list is created where required. Auxiliary space excludes the returned output._

## 🎯 Key Learnings

- Understood the structure of 2D arrays and matrices.
- Learned row-wise and column-wise traversal.
- Practiced nested loops.
- Learned diagonal operations and matrix transpose.
- Understood spiral traversal using four boundaries.
- Improved matrix problem-solving skills.

## 📈 Daily Progress

- [x] Learned 2D array fundamentals.
- [x] Practiced matrix traversal.
- [x] Completed basic matrix problems.
- [x] Solved 4 LeetCode problems.
- [x] Analyzed time and space complexity.
- [x] Uploaded solutions to GitHub.

**Day 03 Completed Successfully! 🚀**
