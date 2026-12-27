# Day 05 – Two Pointers Pattern 🎯

## 📚 Topics Covered

1. Introduction to Two Pointers
2. Left and Right Pointers
3. Opposite-Direction Pointers
4. Same-Direction Pointers
5. Condition-Based Pointer Movement
6. Two Pointers on Sorted Arrays
7. Optimizing Nested Loops
8. In-place Array Modification

## 🧠 Concept Notes

### 1. What is the Two Pointers Technique?

- Two Pointers is an algorithmic technique that uses two index variables to traverse an array or string.
- It helps reduce unnecessary comparisons.
- It can optimize solutions that would otherwise require nested loops.

### 2. Opposite-Direction Pointers

- One pointer starts at the beginning.
- Another pointer starts at the end.
- Both pointers move towards each other based on conditions.

Common applications:
- Reversing an array.
- Checking palindromes.
- Finding pairs in sorted arrays.
- Container With Most Water.

### 3. Same-Direction Pointers

- Both pointers move in the same direction.
- Each pointer performs a different role.
- Useful for in-place modifications and processing sorted arrays.

Common applications:
- Removing duplicates.
- Moving zeros.
- Finding elements in arrays.

### 4. Condition-Based Pointer Movement

- Move the left pointer or right pointer depending on the problem's conditions.
- Identify the correct stopping condition to avoid unnecessary iterations.

## 💻 LeetCode Problems Solved

| No. | Problem | Difficulty |
|---|---|---|
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy |
| 167 | [Two Sum II – Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium |
| 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy |

## ⏱️ Complexity Analysis

| Problem | Time Complexity | Space Complexity |
|---|---|---|
| Container With Most Water | O(n) | O(1) |
| Valid Palindrome | O(n) | O(1)* |
| Two Sum II | O(n) | O(1) |
| Squares of a Sorted Array | O(n) | O(n)** |

*For Valid Palindrome, O(1) auxiliary space assumes characters are compared without creating a cleaned copy of the string.*

**For Squares of a Sorted Array, O(n) space accounts for the returned result array.*

## 🎯 Key Learnings

- Understood the Two Pointers technique.
- Learned opposite-direction and same-direction approaches.
- Practiced pointer movement based on conditions.
- Applied Two Pointers to strings and sorted arrays.
- Learned how to optimize solutions using pointer techniques.
- Practiced analyzing time and space complexity.

## 📈 Daily Progress

- [x] Learned Two Pointers fundamentals.
- [x] Understood pointer movement.
- [x] Solved 4 LeetCode problems.
- [x] Practiced Easy and Medium problems.
- [x] Analyzed time and space complexity.
- [x] Uploaded solutions to GitHub.

**Day 05 Completed Successfully! 🚀**