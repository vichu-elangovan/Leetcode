"""
881. Boats to Save People  (Medium)
https://leetcode.com/problems/boats-to-save-people/

Approach
--------
Each boat carries at most two people and a total weight of at most `limit`.
Find the minimum number of boats.
- Sort the weights.
- The heaviest person must go in some boat. Try to pair them with the
  LIGHTEST person: if they fit together, that is the best partner
  (anyone heavier fits worse), so both board.
- If even the lightest cannot fit with the heaviest, nobody can, so the
  heaviest goes alone.
- Either way the heaviest person is gone (right -= 1) and one boat is
  used (boats += 1). The lightest only leaves (left += 1) when paired.
- left <= right so the last remaining person still gets a boat.

Time:  O(n log n) - sorting dominates, the two-pointer pass is O(n)
Space: O(1) extra - besides the sort
"""


class Solution:
    def numRescueBoats(self, people, limit):
        people.sort()

        left = 0
        right = len(people) - 1
        boats = 0

        while left <= right:
            if people[left] + people[right] <= limit:
                left += 1

            right -= 1
            boats += 1

        return boats


# --- Solved example --------------------------------------------------------
# Input: people = [3, 2, 2, 1], limit = 3
# Sorted: [1, 2, 2, 3]
#
# l=0 (1), r=3 (3): 1+3=4 > 3  -> heaviest alone.  r=2, boats=1
# l=0 (1), r=2 (2): 1+2=3 <= 3 -> share a boat.    l=1, r=1, boats=2
# l=1 (2), r=1 (2): 2+2=4 > 3  -> alone.           r=0, boats=3
# l=1 > r=0, stop
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.numRescueBoats([1, 2], 3))           # 1
    print(s.numRescueBoats([3, 2, 2, 1], 3))     # 3
    print(s.numRescueBoats([3, 5, 3, 4], 5))     # 4
