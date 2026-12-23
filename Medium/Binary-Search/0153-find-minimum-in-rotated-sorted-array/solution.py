"""
153. Find Minimum in Rotated Sorted Array  (Medium)
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Approach
--------
A sorted array was rotated at an unknown point (for example
[0,1,2,4,5,6,7] became [4,5,6,7,0,1,2]). Find the minimum in O(log n).
The minimum is the rotation point, where the order "drops".
- Keep a range [low .. high]. Compare nums[mid] with nums[high]:
    nums[mid] > nums[high]: the drop is to the right of mid, so the
        minimum is in (mid .. high]. mid cannot be it: low = mid + 1
    otherwise the part from mid to high is sorted, so the minimum is at
        mid or to its left. mid could be the answer, so keep it:
        high = mid  (not mid - 1)
- Loop while low < high. The range shrinks until one element is left,
  and that element is the minimum.
- Compare with nums[high], not nums[low]: it gives a clear signal even
  when the array is not rotated at all.
- Assumes distinct values (with duplicates, see problem 154).

Time:  O(log n) - the range halves every step
Space: O(1) - a few variables
"""


class Solution(object):
    def findMin(self, nums):
        low = 0
        high = len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid

        return nums[low]


# --- Solved example --------------------------------------------------------
# Input: nums = [4, 5, 6, 7, 0, 1, 2]
#
# low=0, high=6: mid=3, nums[3]=7 > nums[6]=2 -> low = 4
# low=4, high=6: mid=5, nums[5]=1 > nums[6]=2? No -> high = 5
# low=4, high=5: mid=4, nums[4]=0 > nums[5]=1? No -> high = 4
# low=4 == high=4, stop -> nums[4]
#
# Output: 0
#
# Not-rotated case: nums = [11, 13, 15, 17]
# low=0, high=3: mid=1, 13 > 17? No -> high = 1
# low=0, high=1: mid=0, 11 > 13? No -> high = 0
# low=0 == high=0, stop -> nums[0]
#
# Output: 11

if __name__ == "__main__":
    s = Solution()
    print(s.findMin([3, 4, 5, 1, 2]))        # 1
    print(s.findMin([4, 5, 6, 7, 0, 1, 2]))  # 0
    print(s.findMin([11, 13, 15, 17]))       # 11
