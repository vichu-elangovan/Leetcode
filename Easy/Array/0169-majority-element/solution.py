"""
169. Majority Element  (Easy)
https://leetcode.com/problems/majority-element/

Approach
--------
Return the element that appears more than n / 2 times. It always exists.
Boyer-Moore voting algorithm:
- Keep a candidate and a count (its "votes").
- For each number:
    if count == 0, the old candidate is fully cancelled: this number
    becomes the new candidate.
    if the number equals the candidate, count += 1 (a vote for it)
    otherwise count -= 1 (a different number cancels one vote)
- Each non-majority number can cancel at most one vote of the majority,
  but the majority appears more than half the time, so it survives.
- Relies on the majority element existing (guaranteed here). If it might
  not exist, verify the candidate with one more pass.

Time:  O(n) - one pass
Space: O(1) - two variables (a dictionary of counts would be O(n))
"""


class Solution(object):
    def majorityElement(self, nums):
        candidate = 0
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


# --- Solved example --------------------------------------------------------
# Input: nums = [2, 2, 1, 1, 1, 2, 2]
#
# num=2: count 0 -> candidate=2. Same -> count=1
# num=2: same           -> count=2
# num=1: different      -> count=1
# num=1: different      -> count=0
# num=1: count 0 -> candidate=1. Same -> count=1
# num=2: different      -> count=0
# num=2: count 0 -> candidate=2. Same -> count=1
#
# Output: 2

if __name__ == "__main__":
    s = Solution()
    print(s.majorityElement([3, 2, 3]))                # 3
    print(s.majorityElement([2, 2, 1, 1, 1, 2, 2]))    # 2
    print(s.majorityElement([1]))                      # 1
