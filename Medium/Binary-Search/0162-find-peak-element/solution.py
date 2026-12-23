"""
162. Find Peak Element  (Medium)
https://leetcode.com/problems/find-peak-element/

Approach
--------
A peak is an element strictly greater than its neighbours. Return the
index of any peak, in O(log n). The problem treats the positions outside
the array as negative infinity, so a peak always exists.
The array is not sorted, but binary search still works: compare nums[mid]
with its right neighbour to learn which way is uphill.
- If nums[mid] < nums[mid + 1], the path goes uphill to the right. Keep
  climbing, and a peak must exist on the right (at worst the last
  element, because the outside counts as -infinity): left = mid + 1.
- Otherwise the path goes downhill (or mid is itself a peak), so a peak
  exists at mid or on the left. mid could be the answer, so keep it:
  right = mid.
- Loop while left < right. When one element is left, it is a peak.
- mid + 1 is always valid, because mid < right inside the loop.

Time:  O(log n) - the range halves every step
Space: O(1) - a few variables
"""


class Solution(object):
    def findPeakElement(self, nums):
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < nums[mid + 1]:
                left = mid + 1
            else:
                right = mid

        return left


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 2, 3, 1]
#
# left=0, right=3: mid=1, nums[1]=2 < nums[2]=3 -> uphill, left = 2
# left=2, right=3: mid=2, nums[2]=3 < nums[3]=1? No -> right = 2
# left=2 == right=2, stop -> return 2
#
# Output: 2   (the value 3 is the peak)
#
# Several peaks: nums = [1, 2, 1, 3, 5, 6, 4]
# left=0, right=6: mid=3, 3 < 5 -> left = 4
# left=4, right=6: mid=5, 6 < 4? No -> right = 5
# left=4, right=5: mid=4, 5 < 6 -> left = 5
# left=5 == right=5, stop -> return 5
#
# Output: 5   (index 1, the value 2, is also a valid peak)

if __name__ == "__main__":
    s = Solution()
    print(s.findPeakElement([1, 2, 3, 1]))               # 2
    print(s.findPeakElement([1, 2, 1, 3, 5, 6, 4]))      # 5 (1 is also valid)
    print(s.findPeakElement([1]))                        # 0
