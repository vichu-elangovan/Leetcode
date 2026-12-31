"""
88. Merge Sorted Array  (Easy)
https://leetcode.com/problems/merge-sorted-array/

Approach
--------
nums1 has m real elements followed by n empty slots (zeros). nums2 has n
elements. Both are sorted. Merge nums2 into nums1, in place, sorted.
Merging from the FRONT would overwrite nums1 values not yet used. So merge
from the BACK, where the free slots are, placing the biggest values first.
- p1 = last real element of nums1 (m - 1)
- p2 = last element of nums2 (n - 1)
- p  = write position, the last index of nums1 (m + n - 1)
- While nums2 still has elements (p2 >= 0):
    if nums1 still has elements (p1 >= 0) and nums1[p1] > nums2[p2],
        write nums1[p1] at p and move p1 back
    otherwise write nums2[p2] at p and move p2 back
    move p back
- When nums2 is used up, the remaining nums1 elements are already in
  their correct places, so the loop can stop.
- Check p1 >= 0 first, so we never read nums1[-1] (it wraps around).

Time:  O(m + n) - each element is placed once
Space: O(1) - in place
"""


class Solution(object):
    def merge(self, nums1, m, nums2, n):
        p1 = m - 1
        p2 = n - 1
        p = m + n - 1

        while p2 >= 0:
            if p1 >= 0 and nums1[p1] > nums2[p2]:
                nums1[p] = nums1[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1

            p -= 1

        return nums1


# --- Solved example --------------------------------------------------------
# Input: nums1 = [1, 2, 3, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3
# p1 = 2, p2 = 2, p = 5
#
# 3 > 6? no -> nums1[5] = 6, p2 = 1, p = 4   [1, 2, 3, 0, 0, 6]
# 3 > 5? no -> nums1[4] = 5, p2 = 0, p = 3   [1, 2, 3, 0, 5, 6]
# 3 > 2? yes -> nums1[3] = 3, p1 = 1, p = 2  [1, 2, 3, 3, 5, 6]
# 2 > 2? no -> nums1[2] = 2, p2 = -1, p = 1  [1, 2, 2, 3, 5, 6]
# p2 < 0, stop
#
# Output: [1, 2, 2, 3, 5, 6]

if __name__ == "__main__":
    s = Solution()
    print(s.merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))   # [1, 2, 2, 3, 5, 6]
    print(s.merge([1], 1, [], 0))                         # [1]
    print(s.merge([0], 0, [1], 1))                        # [1]
