"""
410. Split Array Largest Sum  (Hard)
https://leetcode.com/problems/split-array-largest-sum/

Approach
--------
Split nums into k non-empty contiguous subarrays so that the LARGEST
subarray sum is as small as possible. Return that smallest largest sum.
Binary search on the ANSWER (the cap on a subarray's sum):
- If a cap works (k pieces or fewer are enough), any bigger cap works
  too, so caps split into "too small" then "big enough". We want the
  first big-enough one.
- Search range: max(nums) .. sum(nums).
    Lower bound: no element can be split, so the cap must hold the biggest.
    Upper bound: the total sum needs just one piece.
- Check a candidate cap mid greedily:
    add numbers to the current piece while the sum stays <= mid;
    when the next number would exceed mid, start a new piece with it.
    Count the pieces.
- If pieces <= k, mid works. Save it and try smaller (right = mid - 1).
  (Fewer than k pieces is fine: some piece can always be cut further
  without raising the largest sum.)
- Otherwise the cap is too small: try bigger (left = mid + 1).

Time:  O(n log s) - log s caps tried, each checked in O(n) (s = sum of nums)
Space: O(1) - a few variables
"""


class Solution(object):
    def splitArray(self, nums, k):
        left = max(nums)
        right = sum(nums)
        answer = right

        while left <= right:
            mid = (left + right) // 2

            subarrays = 1
            current_sum = 0

            for num in nums:
                if current_sum + num > mid:
                    subarrays += 1
                    current_sum = num
                else:
                    current_sum += num

            if subarrays <= k:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer


# --- Solved example --------------------------------------------------------
# Input: nums = [7, 2, 5, 10, 8], k = 2
# left = 10, right = 32, answer = 32
#
# mid=21: pieces [7,2,5] (14), [10,8] (18)     -> 2 <= 2, works. answer = 21, right = 20
# mid=15: pieces [7,2,5], [10], [8]            -> 3 > 2, too small. left = 16
# mid=18: pieces [7,2,5] (14), [10,8] (18)     -> 2 <= 2, works. answer = 18, right = 17
# mid=16: pieces [7,2,5], [10], [8]            -> 3 > 2, too small. left = 17
# mid=17: pieces [7,2,5], [10], [8]            -> 3 > 2, too small. left = 18
# left=18 > right=17, stop
#
# Output: 18   (split [7, 2, 5] and [10, 8], sums 14 and 18)

if __name__ == "__main__":
    s = Solution()
    print(s.splitArray([7, 2, 5, 10, 8], 2))   # 18
    print(s.splitArray([1, 2, 3, 4, 5], 2))    # 9
    print(s.splitArray([1, 4, 4], 3))          # 4
