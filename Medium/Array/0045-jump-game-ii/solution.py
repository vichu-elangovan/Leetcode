"""
45. Jump Game II  (Medium)
https://leetcode.com/problems/jump-game-ii/

Approach
--------
nums[i] is the maximum jump length from index i. The last index is always
reachable. Return the minimum number of jumps to get there.
Greedy, in layers (like a breadth-first search without a queue):
- current_end: the farthest index reachable with the jumps made so far.
- farthest:    the farthest index reachable with ONE more jump,
               updated at every index: max(farthest, i + nums[i]).
- When i reaches current_end, the current layer is used up, so we must
  jump once more: jumps += 1, and the new boundary is farthest.
- Loop only up to the second-to-last index. Once the last index is
  inside the current reach, no extra jump is needed.
- A single-element array needs 0 jumps.

Time:  O(n) - one pass
Space: O(1) - a few variables
"""


class Solution(object):
    def jump(self, nums):
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps


# --- Solved example --------------------------------------------------------
# Input: nums = [2, 3, 1, 1, 4]   (last index = 4)
# jumps = 0, current_end = 0, farthest = 0
#
# i=0: farthest = max(0, 0+2) = 2.  i == current_end (0)
#      -> jumps = 1, current_end = 2
# i=1: farthest = max(2, 1+3) = 4.  1 == 2? no
# i=2: farthest = max(4, 2+1) = 4.  i == current_end (2)
#      -> jumps = 2, current_end = 4
# i=3: farthest = max(4, 3+1) = 4.  3 == 4? no
# loop ends (the last index is not visited)
#
# Output: 2   (index 0 -> 1 -> 4)
#
# Short array: nums = [1, 2, 3]
# i=0: farthest = 1, i == 0 -> jumps = 1, current_end = 1
# i=1: farthest = 3, i == 1 -> jumps = 2, current_end = 3
#
# Output: 2   (index 0 -> 1 -> 2)

if __name__ == "__main__":
    s = Solution()
    print(s.jump([2, 3, 1, 1, 4]))   # 2
    print(s.jump([2, 3, 0, 1, 4]))   # 2
    print(s.jump([0]))               # 0
    print(s.jump([1, 2, 3]))         # 2
