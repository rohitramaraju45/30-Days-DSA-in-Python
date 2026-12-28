# Day 06 – Sliding Window (Fixed Size) 🪟

**Pattern 2 – Part 1**

## 📚 Concepts Covered

1. Introduction to Sliding Window
2. Understanding a Window
3. Fixed-Size Sliding Window
4. Expanding and Sliding the Window
5. Maintaining a Running Sum
6. Removing the Outgoing Element
7. Avoiding Repeated Calculations

## 🧠 Concept Notes

### 1. What is Sliding Window?

- Sliding Window is an algorithmic technique used to process contiguous elements of an array or string.
- Instead of recalculating values for every subarray, we maintain information about the current window.
- This helps reduce unnecessary repeated calculations.

### 2. Understanding a Window

- A window represents a continuous section of an array or string.
- The window contains a fixed number of elements when using the fixed-size approach.
- We move the window across the input to process different subarrays.

### 3. Fixed-Size Sliding Window

- A fixed-size window always contains exactly K elements.
- First, calculate the result for the initial window.
- Then slide the window one position at a time.

### 4. Maintaining a Running Sum

When moving the window:

- Remove the outgoing element.
- Add the incoming element.
- Update the current window sum.

Formula:

```python
window_sum = window_sum - outgoing_element + incoming_element
```

### 5. Avoiding Repeated Calculations

- Brute force recalculates the sum of every window.
- Sliding Window reuses the previous window's result.
- This can reduce time complexity from O(n × k) to O(n).

## 💻 Basic Practice Problems

1. Find the sum of every subarray of size K.
2. Find the maximum sum of a subarray of size K.
3. Find the minimum sum of a subarray of size K.
4. Find the average of every window of size K.
5. Count the number of vowels in every window of size K.

## 💻 LeetCode Problems Solved

| No. | Problem | Difficulty |
|---|---|---|
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy |
| 1343 | [Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | Medium |
| 1456 | [Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | Medium |
| 1876 | [Substrings of Size Three with Distinct Characters](https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/) | Easy |
| 2461 | [Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/) | Medium |

## ⏱️ Complexity Analysis

| Problem | Time Complexity | Space Complexity |
|---|---|---|
| 643. Maximum Average Subarray I | O(n) | O(1) |
| 1343. Number of Sub-arrays | O(n) | O(1) |
| 1456. Maximum Number of Vowels | O(n) | O(1) |
| 1876. Substrings of Size Three | O(n) | O(1) |
| 2461. Maximum Sum of Distinct Subarrays | O(n) | O(k) |

*Space complexity represents auxiliary space, excluding the returned output. The O(k) space for problem 2461 accounts for the frequency dictionary.*

## 🎯 Key Learnings

- Understood the Sliding Window technique.
- Learned how fixed-size windows work.
- Practiced maintaining a running sum.
- Learned how to remove outgoing elements and add incoming elements.
- Reduced repeated calculations using Sliding Window.
- Applied the pattern to both arrays and strings.
- Practiced time and space complexity analysis.

## 📈 Daily Progress

- [x] Learned Sliding Window fundamentals.
- [x] Understood fixed-size windows.
- [x] Completed 5 basic practice problems.
- [x] Solved 5 LeetCode problems.
- [x] Analyzed time and space complexity.
- [x] Uploaded solutions to GitHub.

**Day 06 Completed Successfully! 🚀**