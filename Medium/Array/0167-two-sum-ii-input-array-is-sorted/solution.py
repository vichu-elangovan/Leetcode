"""
167. Two Sum II - Input Array Is Sorted  (Medium)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

The array is sorted and 1-indexed. Find the two numbers that add up to target.
Exactly one solution exists, and the problem asks for O(1) extra space.

Method 1: Two pointers (best, uses the sorted order)
----------------------------------------------------
- left starts at the smallest number, right at the largest.
- total == target -> found it, return the 1-based indices.
- total  < target -> sum too small, move left up (bigger number).
- total  > target -> sum too big, move right down (smaller number).
Time:  O(n) - each pointer only moves one way
Space: O(1) - just two pointers

Method 2: Hash map (works, but ignores the sorted order)
--------------------------------------------------------
- For each number, look for target - number among the numbers seen so far.
- If found, return [its stored index, current index], both 1-based.
- Otherwise store the current number with its 1-based index.
- Lookup happens BEFORE storing, so a number never pairs with itself.
Time:  O(n) - one pass
Space: O(n) - breaks the constant-space requirement
"""


class Solution:
    # Method 1: two pointers
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

    # Method 2: hash map
    def twoSumHashMap(self, numbers, target):
        seen = {}

        for i in range(len(numbers)):
            need = target - numbers[i]

            if need in seen:
                return [seen[need], i + 1]

            seen[numbers[i]] = i + 1


# --- Solved example --------------------------------------------------------
# Input: numbers = [2, 7, 11, 15], target = 9
#
# Method 1 (two pointers):
# left=0 (2),  right=3 (15): total=17 > 9  -> right=2
# left=0 (2),  right=2 (11): total=13 > 9  -> right=1
# left=0 (2),  right=1 (7):  total=9 == 9  -> return [1, 2]
#
# Method 2 (hash map):
# i=0: need=9-2=7,  not in seen -> seen={2:1}
# i=1: need=9-7=2,  in seen at 1 -> return [1, 2]
#
# Output: [1, 2]

if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))          # [1, 2]
    print(s.twoSum([2, 3, 4], 6))               # [1, 3]
    print(s.twoSum([-1, 0], -1))                # [1, 2]
    print(s.twoSumHashMap([2, 7, 11, 15], 9))   # [1, 2]
    print(s.twoSumHashMap([3, 3], 6))           # [1, 2]
