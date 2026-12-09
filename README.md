# 🧠 LeetCode Quest

> Me vs. the problem set. One solution at a time. 🥊

Hey! 👋 This is my LeetCode logbook: every problem I've cracked, written in **Python** (plus some **SQL**), with the *why* explained, not just the code.

I'm doing this to get really good at DSA and crack placements. Every solution file has the approach, complexity, and a traced example, so future-me never has to re-learn it from scratch.

---

## 🗂️ How it's organised

```
Difficulty / Topic / NNNN-problem-name / solution.py (or solution.sql)
```

Example: `Medium/Array/0560-subarray-sum-equals-k/solution.py`

Every solution file has:

1. 📝 **Approach**: the idea in plain words
2. ⏱️ **Time & space**: how fast, how much memory
3. 🔍 **Solved example**: traced step by step
4. ✅ **Tests**: a few quick checks at the bottom

---

## 🧰 Pattern cheat-sheet

The tricks I keep reusing, with the problems that taught me each one.

| Pattern | The one-line idea | Problems |
|---|---|---|
| 🧮 **Prefix sum** | Build running totals once, answer ranges instantly | 303, 724, 1480 |
| 🗺️ **Prefix sum + hash map** | "Have I seen `sum - k` before?" | 560, 525, 523 |
| ➗ **Prefix sum + remainders** | Same remainder = difference divisible by k | 974 |
| 🔀 **Parity trick** | Odd sum = prefixes with different parity | 1524 |
| ↔️ **Prefix & suffix products** | Left product x right product, no division | 238 |
| 🚀 **Start of sequence only** | Skip anything that has a predecessor | 128 |
| 🐢🐇 **Fast & slow pointers** | Cycles and middles in linked lists | 141, 142, 876, 287 |
| 🔗 **Anti-join / LEFT JOIN** | Keep everyone, then filter the NULLs | 577, 584, 1378, 1581 |
| 🧊 **CROSS JOIN** | Need *every* combination? Build them first | 1280 |

---

## 🎯 What's next

- [ ] Finish the rest of the arrays and strings patterns
- [ ] Hashing round: Group Anagrams, Top K Frequent Elements
- [ ] Stacks, queues, trees
- [ ] First Hard problem 😈

---

## 🤝 Found a bug or a cleaner approach?

Open an issue or a PR. I'm here to learn, so better ideas are always welcome.

*Built one problem at a time. Still going. 🚀*
