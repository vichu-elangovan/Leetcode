"""
33. Search in Rotated Sorted Array  (Medium)
https://leetcode.com/problems/search-in-rotated-sorted-array/

Approach
--------
A sorted array was rotated at an unknown point (for example
[0,1,2,4,5,6,7] became [4,5,6,7,0,1,2]). Find target in O(log n).
Key fact: at every step, at least ONE of the two halves around mid is sorted.
- If nums[mid] == target, return mid.
- If nums[low] <= nums[mid], the left half [low .. mid] is sorted
  (<= so a one-element left half counts as sorted).
    if nums[low] <= target < nums[mid], target is in the left half:
        high = mid - 1
    otherwise search the right half: low = mid + 1
- Otherwise the right half [mid .. high] is sorted.
    if nums[mid] < target <= nums[high], target is in the right half:
        low = mid + 1
    otherwise search the left half: high = mid - 1
- If the range becomes empty, return -1.
- Assumes distinct values (with duplicates the sorted half can't be told).

Time:  O(log n) - the range halves every step
Space: O(1) - a few variables
"""


class Solution(object):
    def search(self, nums, target):
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid

            # The left half is sorted
            if nums[low] <= nums[mid]:
                # Does the target belong to the left half?
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1

            # Otherwise the right half is sorted
            else:
                # Does the target belong to the right half?
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1

        return -1


# --- Solved example --------------------------------------------------------
# Input: nums = [4, 5, 6, 7, 0, 1, 2], target = 0
#
# low=0, high=6: mid=3, nums[3]=7. Left half [4..7] is sorted (4 <= 7).
#                Is 4 <= 0 < 7? No -> low = 4
# low=4, high=6: mid=5, nums[5]=1. Left half [0, 1] is sorted (0 <= 1).
#                Is 0 <= 0 < 1? Yes -> high = 4
# low=4, high=4: mid=4, nums[4]=0 == 0 -> return 4
#
# Output: 4
#
# Not-found case: target = 3
# low=0, high=6: mid=3 (7). Left sorted. 4 <= 3? No -> low = 4
# low=4, high=6: mid=5 (1). Left [0,1] sorted. 0 <= 3 < 1? No -> low = 6
# low=6, high=6: mid=6 (2). Left sorted. 2 <= 3 < 2? No -> low = 7
# low=7 > high=6, stop -> return -1

if __name__ == "__main__":
    s = Solution()
    print(s.search([4, 5, 6, 7, 0, 1, 2], 0))   # 4
    print(s.search([4, 5, 6, 7, 0, 1, 2], 3))   # -1
    print(s.search([1], 0))                     # -1
