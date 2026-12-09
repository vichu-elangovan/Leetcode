# LeetCode 128 – Longest Consecutive Sequence

**Topic:** Array Hashing  
**Approach:** Dictionary

## 1. Problem

Given an unsorted array of integers, find the length of the longest sequence of consecutive elements.

The elements in the sequence do not need to be next to each other in the original array.

**Example:**

Input:
```python
nums = [100, 4, 200, 1, 3, 2]
```

The longest consecutive sequence is:

```text
1 → 2 → 3 → 4
```

Output:
```python
4
```

Explanation: The longest consecutive sequence contains four numbers.

## 2. Concept – Dictionary

A dictionary stores data in key-value pairs.

For this problem, we use the dictionary to check whether a number exists.

Example:

```python
nums = [100, 4, 200, 1, 3, 2]

num_dict = {}

for num in nums:
    num_dict[num] = 1

print(num_dict)
```

Output:

```python
{
    100: 1,
    4: 1,
    200: 1,
    1: 1,
    3: 1,
    2: 1
}
```

Here:
- Dictionary keys represent the numbers.
- Values are placeholders (`1`).
- We mainly use the keys for membership checking.

## 3. Key Idea

The main trick is to start counting only when the previous number does not exist.

Condition:

```python
if num - 1 not in num_dict:
```

Explanation:

- If the previous number exists, skip the current number.
- If the previous number does not exist, the current number is the beginning of a sequence.
- Start counting consecutive numbers from that point.

**Example:**

For the sequence:

```text
1 → 2 → 3 → 4
```

| Number | Previous number | Action |
|---|---|---|
| 1 | 0 is absent | Start counting |
| 2 | 1 exists | Skip |
| 3 | 2 exists | Skip |
| 4 | 3 exists | Skip |

This prevents repeatedly counting the same sequence.

## 4. Python Solution – Dictionary

```python
class Solution:
    def longestConsecutive(self, nums):
        num_dict = {}

        for num in nums:
            num_dict[num] = 1

        longest = 0

        for num in num_dict:

            if num - 1 not in num_dict:

                count = 1
                current = num

                while current + 1 in num_dict:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest
```

## 5. Dry Run

Input:

```python
nums = [100, 4, 200, 1, 3, 2]
```

**Step 1 – Create dictionary**

```python
num_dict = {
    100: 1,
    4: 1,
    200: 1,
    1: 1,
    3: 1,
    2: 1
}
```

**Step 2 – Find starting numbers**

| num | Is `num - 1` present? | Action |
|---|---|---|
| 100 | 99 – No | Start |
| 4 | 3 – Yes | Skip |
| 200 | 199 – No | Start |
| 1 | 0 – No | Start |
| 3 | 2 – Yes | Skip |
| 2 | 1 – Yes | Skip |

**Step 3 – Count consecutive numbers**

Starting at 100:
- 100 exists.
- 101 does not exist.
- Count = 1.

Starting at 200:
- 200 exists.
- 201 does not exist.
- Count = 1.

Starting at 1:
- 1 exists → count = 1.
- 2 exists → count = 2.
- 3 exists → count = 3.
- 4 exists → count = 4.
- 5 does not exist → stop.

Final longest length = 4.

Output:

```python
4
```

## 6. Complexity Analysis

**Time Complexity: O(n) average**

- First loop inserts all numbers into the dictionary.
- Second loop checks for sequence starting points.
- Each sequence is counted only from its starting number.
- Dictionary membership checking takes O(1) average time.

**Space Complexity: O(n)**

- The dictionary stores up to n distinct numbers.

## 7. Important Dictionary Operations

```python
num_dict = {}

# Insert a number
num_dict[num] = 1

# Check whether a number exists
if num in num_dict:

# Check whether the previous number exists
if num - 1 in num_dict:

# Check whether the next number exists
if num + 1 in num_dict:
```

## 8. Remember

1. Use a dictionary to store all numbers as keys.
2. Use `num - 1 not in num_dict` to identify the start of a sequence.
3. Use `while current + 1 in num_dict` to count consecutive numbers.
4. Use `max(longest, count)` to maintain the maximum sequence length.
5. The dictionary values are not important here; the keys are used for lookup.

---

**Day 2 – Problem 3 Completed!**

Next Problem: **LeetCode 347 – Top K Frequent Elements**
