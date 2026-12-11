"""
977. Squares of a Sorted Array  (Easy)
https://leetcode.com/problems/squares-of-a-sorted-array/

Approach
--------
nums is sorted, but negatives become large positives when squared, so
squaring in place breaks the order. The biggest square is always at one
of the two ENDS of the array.
- Use two pointers: left at the start, right at the end.
- Fill the result from the back (position = last index) towards the front.
- Compare abs(nums[left]) and abs(nums[right]). The bigger one gives the
  biggest remaining square: write it at `position`, then move that pointer
  inward.
- Use left <= right so the last remaining element is also handled.

Time:  O(n) - each element is placed once
Space: O(1) extra - result is the required output
"""


class Solution:
    def sortedSquares(self, nums):
        left = 0
        right = len(nums) - 1

        result = [0] * len(nums)

        position = len(nums) - 1

        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result[position] = nums[left] ** 2
                left += 1
            else:
                result[position] = nums[right] ** 2
                right -= 1

            position -= 1

        return result


# --- Solved example --------------------------------------------------------
# Input: nums = [-4, -1, 0, 3, 10]
#
# pos=4: |-4|=4  vs |10|=10 -> take right: result[4]=100, right=3
# pos=3: |-4|=4  vs |3|=3   -> take left:  result[3]=16,  left=1
# pos=2: |-1|=1  vs |3|=3   -> take right: result[2]=9,   right=2
# pos=1: |-1|=1  vs |0|=0   -> take left:  result[1]=1,   left=2
# pos=0: |0|=0   vs |0|=0   -> take right: result[0]=0,   right=1
# left (2) > right (1), stop
#
# Output: [0, 1, 9, 16, 100]

if __name__ == "__main__":
    s = Solution()
    print(s.sortedSquares([-4, -1, 0, 3, 10]))   # [0, 1, 9, 16, 100]
    print(s.sortedSquares([-7, -3, 2, 3, 11]))   # [4, 9, 9, 49, 121]
    print(s.sortedSquares([-5, -3, -2, -1]))     # [1, 4, 9, 25]
