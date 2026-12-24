# 🧠 LeetCode Quest

> Me vs. the problem set. One solution at a time. 🥊

Hey! 👋 This is my LeetCode logbook: every problem I've cracked, written in **Python** (plus some **SQL**), with the *why* explained, not just the code.

I'm doing this to get really good at DSA and crack placements. Every solution file has the approach, complexity, and a traced example, so future-me never has to re-learn it from scratch.

---

## 🗂️ How it's organised

```
Difficulty / Topic / NNNN-problem-name / solution.py (or solution.sql)
```

Example: `Medium/Sliding-Window/0424-longest-repeating-character-replacement/solution.py`

Every solution file has:

1. 📝 **Approach**: the idea in plain words
2. ⏱️ **Time & space**: how fast, how much memory
3. 🔍 **Solved example**: traced step by step
4. ✅ **Tests**: a few quick checks at the bottom

---

## 🧰 Pattern cheat-sheet

The tricks I keep reusing, with the problems that taught me each one.

### 🧮 Prefix sums

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Prefix sum** | Build running totals once, answer ranges instantly | 303, 724, 1991, 1480 |
| **Prefix sum + hash map** | "Have I seen `sum - k` before?" | 560, 525, 523 |
| **Prefix sum + remainders** | Same remainder = difference divisible by k | 974 |
| **Parity trick** | Odd sum = prefixes with different parity | 1524 |
| **Prefix & suffix products** | Left product x right product, no division | 238 |

### 👉👈 Two pointers

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Sorted + two pointers** | Move the pointer that can still improve the sum | 167, 15, 881 |
| **Pointers from both ends** | Move the shorter side, or fill the answer from the back | 11, 977, 125 |
| **Slow & fast write pointer** | Keep one pointer for "where to write next" | 26, 80 |
| **Dutch national flag** | Three pointers split the array into zones | 75 |
| **Fast & slow in linked lists** | Cycles and middles | 141, 142, 876, 287 |

### 🪟 Sliding window

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Fixed window** | Add the new element, remove the old one | 643, 1456 |
| **Fixed window + counts** | Compare letter counts as the window slides | 567, 438 |
| **Longest valid window** | Grow right, shrink left only when the rule breaks | 3, 424 |
| **Shortest valid window** | Shrink left *while* the window is still good | 209, 76 |

### 🔍 Binary search

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Classic search** | Halve the range; a miss leaves `left` at the insert spot | 704, 35 |
| **Boundaries** | Record the match, keep searching one direction | 34 |
| **Which half is sorted?** | Decide the sorted half, then ask if the target is in it | 33 |
| **Shrink to one element** | `left = mid + 1` / `right = mid`, return what's left | 153, 162 |

### 📏 Intervals & matrices

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Sort by start, merge** | Compare only with the last merged interval | 56 |
| **Sort by end, greedy** | Keep what finishes earliest | 435, 452 |
| **Transform in two steps** | Transpose + reverse = rotate | 48 |
| **Shrinking boundaries** | Four walls closing in, guard the last row/column | 54 |
| **Use the input as scratch** | First row and column become the markers | 73 |

### 🗺️ Hashing & friends

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Seen / counts map** | Presence, counts, or last index per value | 217, 219, 349, 350, 383 |
| **Canonical key** | Same key = same group | 49 |
| **Start of sequence only** | Skip anything that has a predecessor | 128 |
| **Expand from the center** | Try every center, odd and even | 5 |
| **Merge sort on a list** | Middle + split + merge | 148 |
| **Next permutation** | Pivot, swap, reverse the tail | 31 |

### 🧊 SQL

| Pattern | The one-line idea | Problems |
|---|---|---|
| **Anti-join / LEFT JOIN** | Keep everyone, then filter the NULLs | 577, 584, 1378, 1581 |
| **CROSS JOIN** | Need *every* combination? Build them first | 1280 |
| **CASE inside aggregates** | `AVG(CASE ...)` for percentages | 1211 |
| **COUNT DISTINCT** | Repeats in the rows? Count each once | 2356 |

---

## 🎯 What's next

- [x] Prefix sums, two pointers, sliding window
- [x] Hashing round (Group Anagrams and friends)
- [x] Binary search basics
- [x] First Hard problem 😈
- [ ] Top K Frequent Elements
- [ ] Binary search on the *answer* (Koko Eating Bananas)
- [ ] Stacks, queues, trees
- [ ] Heaps, backtracking, dynamic programming

---

## 🤝 Found a bug or a cleaner approach?

Open an issue or a PR. I'm here to learn, so better ideas are always welcome.

*Built one problem at a time. Still going. 🚀*
