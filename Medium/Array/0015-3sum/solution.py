"""
15. 3Sum  (Medium)
https://leetcode.com/problems/3sum/

Approach
--------
Find all unique triplets that add up to 0.
- Sort the array. Sorting lets us use two pointers and skip duplicates easily.
- Fix the first number nums[i]. Then look for two numbers in the rest of
  the array (i+1 .. end) that add up to -nums[i], using left and right pointers.
- total = nums[i] + nums[left] + nums[right]
    total == 0 -> record the triplet, move both pointers inward
    total  < 0 -> sum too small, move left up (bigger number)
    total  > 0 -> sum too big, move right down (smaller number)
- Avoid duplicate triplets:
    skip i if nums[i] equals nums[i-1] (same first value already done)
    after a hit, skip left/right past values equal to their neighbours.

Time:  O(n^2) - sorting is O(n log n), then n times a two-pointer pass
Space: O(1) extra - besides the sort and the output list
"""


class Solution:
    def threeSum(self, nums):
        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result


# --- Solved example --------------------------------------------------------
# Input: nums = [-1, 0, 1, 2, -1, -4]
# Sorted: [-4, -1, -1, 0, 1, 2]
#
# i=0 (-4): left=1, right=5
#   -4 + -1 + 2 = -3 < 0 -> left=2
#   -4 + -1 + 2 = -3 < 0 -> left=3
#   -4 +  0 + 2 = -2 < 0 -> left=4
#   -4 +  1 + 2 = -1 < 0 -> left=5, pointers meet, done
# i=1 (-1): left=2, right=5
#   -1 + -1 + 2 =  0 -> record [-1, -1, 2], left=3, right=4
#   -1 +  0 + 1 =  0 -> record [-1, 0, 1],  left=4, right=3, done
# i=2 (-1): same as nums[1] -> skip
# i=3 (0):  left=4, right=5: 0 + 1 + 2 = 3 > 0 -> right=4, done
# i=4 (1):  left=5, right=5, nothing to check
#
# Output: [[-1, -1, 2], [-1, 0, 1]]

if __name__ == "__main__":
    s = Solution()
    print(s.threeSum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
    print(s.threeSum([0, 1, 1]))              # []
    print(s.threeSum([0, 0, 0]))              # [[0, 0, 0]]
