"""
27. Remove Element  (Easy)
https://leetcode.com/problems/remove-element/

Approach
--------
Remove every occurrence of val from nums, in place, and return the number
of elements left (k). Only the first k positions are checked, in any
content beyond them.
- k is the next position to write.
- Walk through nums. If num != val, it is a keeper: write it at nums[k]
  and move k forward.
- Writing while iterating is safe: k is never ahead of the element
  being read, so only already-checked cells are overwritten.
- The order of the kept elements is preserved.

Time:  O(n) - one pass
Space: O(1) - in place
"""


class Solution(object):
    def removeElement(self, nums, val):
        k = 0

        for num in nums:
            if num != val:
                nums[k] = num
                k += 1

        return k


# --- Solved example --------------------------------------------------------
# Input: nums = [3, 2, 2, 3], val = 3
# k = 0
#
# num=3: equals val -> skip.
# num=2: keep -> nums[0] = 2, k = 1   [2, 2, 2, 3]
# num=2: keep -> nums[1] = 2, k = 2   [2, 2, 2, 3]
# num=3: equals val -> skip.
#
# Return 2. The first two elements are [2, 2].
#
# Output: 2

if __name__ == "__main__":
    s = Solution()

    nums = [3, 2, 2, 3]
    k = s.removeElement(nums, 3)
    print(k, nums[:k])   # 2 [2, 2]

    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = s.removeElement(nums, 2)
    print(k, nums[:k])   # 5 [0, 1, 3, 0, 4]

    nums = []
    print(s.removeElement(nums, 1))   # 0
