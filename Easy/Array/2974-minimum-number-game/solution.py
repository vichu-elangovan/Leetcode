"""
2974. Minimum Number Game  (Easy)
https://leetcode.com/problems/minimum-number-game/

Approach
--------
nums has an even length. Each round:
  Alice removes the smallest number, then Bob removes the smallest of
  what is left. Then Bob appends HIS number to arr first, and Alice
  appends hers.
So after sorting, every pair (a, b) of neighbours, with a smaller, goes
into the result as [b, a]: the pair is simply swapped.
- Sort nums.
- Walk through it two at a time and swap nums[i] with nums[i + 1].
- Return nums. (The even length means no element is left without a partner.)

Time:  O(n log n) - the sort dominates, the swapping pass is O(n)
Space: O(1) extra - sorting and swapping happen in place
"""


class Solution(object):
    def numberGame(self, nums):
        nums.sort()

        for i in range(0, len(nums), 2):
            nums[i], nums[i + 1] = nums[i + 1], nums[i]

        return nums


# --- Solved example --------------------------------------------------------
# Input: nums = [5, 4, 2, 3]
# Sorted: [2, 3, 4, 5]
#
# Playing the game:
#   Round 1: Alice removes 2, Bob removes 3 -> Bob appends 3, Alice appends 2
#            arr = [3, 2]
#   Round 2: Alice removes 4, Bob removes 5 -> arr = [3, 2, 5, 4]
#
# With the shortcut (swap each sorted pair):
#   i=0: swap 2 and 3 -> [3, 2, 4, 5]
#   i=2: swap 4 and 5 -> [3, 2, 5, 4]
#
# Output: [3, 2, 5, 4]

if __name__ == "__main__":
    s = Solution()
    print(s.numberGame([5, 4, 2, 3]))        # [3, 2, 5, 4]
    print(s.numberGame([2, 5]))              # [5, 2]
    print(s.numberGame([7, 1, 3, 9, 4, 2]))  # [2, 1, 4, 3, 9, 7]
