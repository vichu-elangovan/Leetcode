"""
80. Remove Duplicates from Sorted Array II  (Medium)
https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Approach
--------
The array is sorted, and each value may appear at most twice. Modify it
in place and return the new length.
- The first two elements are always allowed, so start writing at i = 2.
- i is the next write position. j scans the rest of the array.
- nums[i - 2] is the element two places back in the RESULT built so far.
  If nums[j] differs from it, then nums[j] has appeared fewer than two
  times in the result, so keep it: nums[i] = nums[j], i += 1.
- If it equals nums[i - 2], the result already ends with two copies of
  this value (the array is sorted), so skip it.
- Replace the 2 with k to allow each value at most k times.

Time:  O(n) - one pass
Space: O(1) - in place
"""


class Solution:
    def removeDuplicates(self, nums):
        if len(nums) <= 2:
            return len(nums)

        i = 2

        for j in range(2, len(nums)):
            if nums[j] != nums[i - 2]:
                nums[i] = nums[j]
                i += 1

        return i


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 1, 1, 2, 2, 3]
# i = 2
#
# j=2: nums[2]=1 vs nums[0]=1 -> equal, skip.
# j=3: nums[3]=2 vs nums[0]=1 -> differ, nums[2]=2, i=3.  [1,1,2,2,2,3]
# j=4: nums[4]=2 vs nums[1]=1 -> differ, nums[3]=2, i=4.  [1,1,2,2,2,3]
# j=5: nums[5]=3 vs nums[2]=2 -> differ, nums[4]=3, i=5.  [1,1,2,2,3,3]
#
# Return 5. The first five elements are [1, 1, 2, 2, 3].

if __name__ == "__main__":
    s = Solution()

    nums = [1, 1, 1, 2, 2, 3]
    k = s.removeDuplicates(nums)
    print(k, nums[:k])   # 5 [1, 1, 2, 2, 3]

    nums = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = s.removeDuplicates(nums)
    print(k, nums[:k])   # 7 [0, 0, 1, 1, 2, 3, 3]
