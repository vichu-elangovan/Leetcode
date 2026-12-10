"""
349. Intersection of Two Arrays  (Easy)
https://leetcode.com/problems/intersection-of-two-arrays/

Approach
--------
We need the values that appear in both arrays, each one only once.
- Put every number of nums1 into a hash structure. Duplicates in nums1
  collapse automatically.
- Scan nums2. If a number is in the structure, it is in both arrays:
  add it to the result.
- Delete it from the structure right away, so a repeated value in nums2
  cannot be added a second time. This keeps the result unique.

Time:  O(n + m) - one pass over each array, O(1) average per lookup
Space: O(n) - the hash structure for nums1
"""


class Solution:
    def intersection(self, nums1, nums2):
        seen = {}

        for num in nums1:
            seen[num] = 1

        result = []

        for num in nums2:
            if num in seen:
                result.append(num)
                del seen[num]

        return result


# --- Solved example --------------------------------------------------------
# Input: nums1 = [1, 2, 2, 1], nums2 = [2, 2]
# seen after nums1: {1, 2}
#
# num=2: in seen -> result=[2], delete 2 -> seen={1}
# num=2: not in seen anymore -> skip
#
# Output: [2]

if __name__ == "__main__":
    s = Solution()
    print(s.intersection([1, 2, 2, 1], [2, 2]))              # [2]
    print(s.intersection([4, 9, 5], [9, 4, 9, 8, 4]))        # [9, 4]
    print(s.intersection([1, 2], [3, 4]))                    # []
