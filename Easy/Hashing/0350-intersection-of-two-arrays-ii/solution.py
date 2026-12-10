"""
350. Intersection of Two Arrays II  (Easy)
https://leetcode.com/problems/intersection-of-two-arrays-ii/

Approach
--------
Unlike 349, duplicates count: a value must appear in the result as many
times as it appears in BOTH arrays (the smaller of the two counts).
- Count how many times each number appears in nums1 (frequency map).
- Scan nums2. If a number is in the map with a count above 0, it is a
  match: add it to the result and use up one copy (count -= 1).
- When the count hits 0, further copies in nums2 are ignored, so we
  never take more copies than nums1 has.

Time:  O(n + m) - one pass over each array, O(1) average per lookup
Space: O(n) - the frequency map for nums1
"""


class Solution:
    def intersect(self, nums1, nums2):
        frequency = {}

        for num in nums1:
            frequency[num] = frequency.get(num, 0) + 1

        result = []

        for num in nums2:
            if num in frequency and frequency[num] > 0:
                result.append(num)
                frequency[num] -= 1

        return result


# --- Solved example --------------------------------------------------------
# Input: nums1 = [4, 9, 5], nums2 = [9, 4, 9, 8, 4]
# frequency after nums1: {4: 1, 9: 1, 5: 1}
#
# num=9: count 1 > 0 -> result=[9],    frequency[9]=0
# num=4: count 1 > 0 -> result=[9, 4], frequency[4]=0
# num=9: count is 0  -> skip
# num=8: not in map  -> skip
# num=4: count is 0  -> skip
#
# Output: [9, 4]

if __name__ == "__main__":
    s = Solution()
    print(s.intersect([1, 2, 2, 1], [2, 2]))          # [2, 2]
    print(s.intersect([4, 9, 5], [9, 4, 9, 8, 4]))    # [9, 4]
    print(s.intersect([1, 2], [3, 4]))                # []
