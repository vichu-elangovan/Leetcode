"""
219. Contains Duplicate II  (Easy)
https://leetcode.com/problems/contains-duplicate-ii/

Approach
--------
We need two equal numbers whose indices differ by at most k.
- Keep a dictionary seen: number -> the LAST index where it appeared.
- At index i, if nums[i] is already in seen and i - seen[nums[i]] <= k,
  we found a close duplicate. Return True.
- Always update seen[nums[i]] = i afterwards. The most recent index is
  the closest one, so it is the best candidate for future matches.
- If the loop ends with no match, return False.

Time:  O(n) - one pass, O(1) average per dictionary operation
Space: O(n) - up to n distinct numbers stored
"""


class Solution:
    def containsNearbyDuplicate(self, nums, k):
        seen = {}

        for i in range(len(nums)):
            num = nums[i]

            if num in seen:
                if i - seen[num] <= k:
                    return True

            seen[num] = i

        return False


# --- Solved example --------------------------------------------------------
# Input: nums = [1, 2, 3, 1, 2, 3], k = 2
# seen = {}
#
# i=0: num=1, not seen.                       seen={1:0}
# i=1: num=2, not seen.                       seen={1:0, 2:1}
# i=2: num=3, not seen.                       seen={1:0, 2:1, 3:2}
# i=3: num=1, seen at 0, gap 3-0=3 > 2 -> no. seen={1:3, 2:1, 3:2}
# i=4: num=2, seen at 1, gap 4-1=3 > 2 -> no. seen={1:3, 2:4, 3:2}
# i=5: num=3, seen at 2, gap 5-2=3 > 2 -> no. seen={1:3, 2:4, 3:5}
#
# Output: False

if __name__ == "__main__":
    s = Solution()
    print(s.containsNearbyDuplicate([1, 2, 3, 1], 3))        # True
    print(s.containsNearbyDuplicate([1, 0, 1, 1], 1))        # True
    print(s.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2))  # False
