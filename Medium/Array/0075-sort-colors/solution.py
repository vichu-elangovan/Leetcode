"""
75. Sort Colors  (Medium)
https://leetcode.com/problems/sort-colors/

Approach
--------
Sort an array of 0s, 1s and 2s in place, in one pass, without a sort call
(Dutch National Flag algorithm). Three pointers split the array into zones:
    [0 .. low-1]     all 0s
    [low .. mid-1]   all 1s
    [mid .. high]    not checked yet
    [high+1 .. end]  all 2s
- Look at nums[mid]:
    0 -> swap with nums[low], then low += 1 and mid += 1.
         (what comes back from low is a known 1, so mid can move on)
    1 -> already in the right zone: mid += 1.
    2 -> swap with nums[high], then high -= 1.
         Do NOT move mid: the value swapped in from the right is unchecked.
- Stop when mid passes high (<= keeps the last unchecked element in play).

Time:  O(n) - one pass, mid or high moves every step
Space: O(1) - in place
"""


class Solution(object):
    def sortColors(self, nums):
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1


# --- Solved example --------------------------------------------------------
# Input: nums = [2, 0, 2, 1, 1, 0]
# low = 0, mid = 0, high = 5
#
# mid=0: 2 -> swap with high(5): [0, 0, 2, 1, 1, 2], high=4   (mid stays)
# mid=0: 0 -> swap with low(0):  [0, 0, 2, 1, 1, 2], low=1, mid=1
# mid=1: 0 -> swap with low(1):  [0, 0, 2, 1, 1, 2], low=2, mid=2
# mid=2: 2 -> swap with high(4): [0, 0, 1, 1, 2, 2], high=3   (mid stays)
# mid=2: 1 -> mid=3
# mid=3: 1 -> mid=4
# mid=4 > high=3, stop
#
# Output: [0, 0, 1, 1, 2, 2]

if __name__ == "__main__":
    s = Solution()

    nums = [2, 0, 2, 1, 1, 0]
    s.sortColors(nums)
    print(nums)   # [0, 0, 1, 1, 2, 2]

    nums = [2, 0, 1]
    s.sortColors(nums)
    print(nums)   # [0, 1, 2]

    nums = [1]
    s.sortColors(nums)
    print(nums)   # [1]
