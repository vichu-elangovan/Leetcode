"""
31. Next Permutation  (Medium)
https://leetcode.com/problems/next-permutation/

Approach
--------
Rearrange nums, in place, into the next larger permutation. If it is
already the largest, wrap around to the smallest (ascending order).
We want a result only slightly bigger, so change as far RIGHT as possible.
1. Find the pivot: scanning from the right, the first index i with
   nums[i] < nums[i + 1]. Everything after the pivot is in descending
   order (already the biggest arrangement of that tail).
   If there is no pivot, the whole array is descending: reverse it
   to get the smallest permutation, and stop.
2. Find the smallest value to the right of the pivot that is bigger than
   nums[pivot]. The tail is descending, so scanning from the right, the
   first value that is bigger is that one. Swap it with the pivot.
3. Reverse the tail after the pivot. It is still descending after the
   swap, so reversing makes it ascending: the smallest arrangement.

Time:  O(n) - at most three passes
Space: O(1) - in place, two pointers for the reversal
"""


class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)

        # 1. Find the pivot
        pivot = -1
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                pivot = i
                break

        # No pivot: descending order, wrap around to the smallest
        if pivot == -1:
            nums.reverse()
            return

        # 2. Swap with the smallest bigger value on the right
        for i in range(n - 1, pivot, -1):
            if nums[i] > nums[pivot]:
                nums[pivot], nums[i] = nums[i], nums[pivot]
                break

        # 3. Reverse the tail after the pivot
        left, right = pivot + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 3, 5, 4, 2]
#
# 1. Pivot: from the right, 4 < 2? no. 5 < 4? no. 3 < 5? yes -> pivot = 1 (value 3)
#    Tail after pivot: [5, 4, 2] (descending)
# 2. Smallest value right of the pivot that is bigger than 3:
#    from the right: 2 > 3? no. 4 > 3? yes -> swap 3 and 4
#    [1, 4, 5, 3, 2]
# 3. Reverse the tail [5, 3, 2] -> [2, 3, 5]
#    [1, 4, 2, 3, 5]
#
# Output: [1, 4, 2, 3, 5]

if __name__ == "__main__":
    s = Solution()

    nums = [1, 2, 3]
    s.nextPermutation(nums)
    print(nums)   # [1, 3, 2]

    nums = [3, 2, 1]
    s.nextPermutation(nums)
    print(nums)   # [1, 2, 3]

    nums = [1, 1, 5]
    s.nextPermutation(nums)
    print(nums)   # [1, 5, 1]

    nums = [1, 3, 5, 4, 2]
    s.nextPermutation(nums)
    print(nums)   # [1, 4, 2, 3, 5]
