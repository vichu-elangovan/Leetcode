"""
34. Find First and Last Position of Element in Sorted Array  (Medium)
https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Approach
--------
Return the first and last index of target in a sorted array, or [-1, -1]
if it is absent. It must run in O(log n), so walking outward from one
found copy is not allowed (that is O(n) if everything is equal).
Run two binary searches that do NOT stop at the first match:
- findFirst: when nums[mid] == target, remember mid as a candidate and
  keep searching the LEFT side (high = mid - 1) for an earlier copy.
- findLast: when nums[mid] == target, remember mid as a candidate and
  keep searching the RIGHT side (low = mid + 1) for a later copy.
- Otherwise the search is the usual one: go right if nums[mid] < target,
  left if it is bigger.
- result starts at -1, so a missing target gives -1 from both searches.

Time:  O(log n) - two binary searches
Space: O(1) - a few variables
"""


class Solution(object):
    def searchRange(self, nums, target):

        def findFirst(nums, target):
            low = 0
            high = len(nums) - 1
            result = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    result = mid
                    high = mid - 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return result

        def findLast(nums, target):
            low = 0
            high = len(nums) - 1
            result = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    result = mid
                    low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return result

        first = findFirst(nums, target)
        last = findLast(nums, target)

        return [first, last]


# --- Solved example --------------------------------------------------------
# Input: nums = [5, 7, 7, 8, 8, 10], target = 8
#
# findFirst:
# low=0, high=5: mid=2, 7 < 8            -> low = 3
# low=3, high=5: mid=4, 8 == 8 -> result=4, high = 3
# low=3, high=3: mid=3, 8 == 8 -> result=3, high = 2
# low=3 > high=2, stop -> first = 3
#
# findLast:
# low=0, high=5: mid=2, 7 < 8            -> low = 3
# low=3, high=5: mid=4, 8 == 8 -> result=4, low = 5
# low=5, high=5: mid=5, 10 > 8           -> high = 4
# low=5 > high=4, stop -> last = 4
#
# Output: [3, 4]
#
# Not-found case: target = 6
# findFirst: mid=2 (7) > 6 -> high=1; mid=0 (5) < 6 -> low=1;
#            mid=1 (7) > 6 -> high=0; stop -> -1
# findLast gives -1 the same way.
#
# Output: [-1, -1]

if __name__ == "__main__":
    s = Solution()
    print(s.searchRange([5, 7, 7, 8, 8, 10], 8))   # [3, 4]
    print(s.searchRange([5, 7, 7, 8, 8, 10], 6))   # [-1, -1]
    print(s.searchRange([], 0))                    # [-1, -1]
