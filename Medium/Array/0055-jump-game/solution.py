"""
55. Jump Game  (Medium)
https://leetcode.com/problems/jump-game/

Approach
--------
nums[i] is the maximum jump length from index i. Starting at index 0,
can you reach the last index?
Greedy: track only the farthest index you can reach (max_reach).
- Walk left to right. At index i:
    if i > max_reach, index i cannot be reached, and neither can anything
    beyond it: return False.
    otherwise update max_reach = max(max_reach, i + nums[i]).
- If max_reach reaches the last index (len(nums) - 1), return True at once.
- You never need to choose a specific jump: if you can reach index i, you
  can also reach everything before it.

Time:  O(n) - one pass
Space: O(1) - one variable
"""


class Solution(object):
    def canJump(self, nums):
        max_reach = 0

        for i, jump in enumerate(nums):
            if i > max_reach:
                return False

            max_reach = max(max_reach, i + jump)

            if max_reach >= len(nums) - 1:
                return True

        return True


# --- Solved example --------------------------------------------------------
# Input: nums = [2, 3, 1, 1, 4]   (last index = 4)
#
# i=0: 0 > 0? no. max_reach = max(0, 0+2) = 2.   2 >= 4? no
# i=1: 1 > 2? no. max_reach = max(2, 1+3) = 4.   4 >= 4? yes -> return True
#
# Output: True
#
# Stuck case: nums = [3, 2, 1, 0, 4]
# i=0: max_reach = 3
# i=1: max_reach = max(3, 3) = 3
# i=2: max_reach = max(3, 3) = 3
# i=3: max_reach = max(3, 3) = 3   (the 0 cannot move us forward)
# i=4: 4 > 3 -> return False
#
# Output: False

if __name__ == "__main__":
    s = Solution()
    print(s.canJump([2, 3, 1, 1, 4]))   # True
    print(s.canJump([3, 2, 1, 0, 4]))   # False
    print(s.canJump([0]))               # True
