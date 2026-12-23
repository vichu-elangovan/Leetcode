"""
125. Valid Palindrome  (Easy)
https://leetcode.com/problems/valid-palindrome/

Approach
--------
A string is a valid palindrome if, after ignoring everything that is not
a letter or digit and ignoring case, it reads the same both ways.
- Use two pointers: left at the start, right at the end.
- If s[left] is not alphanumeric, move left forward and re-check (continue).
- If s[right] is not alphanumeric, move right backward and re-check.
- When both are alphanumeric, compare them in lowercase. If they differ,
  return False. Otherwise move both inward.
- If the pointers meet or cross without a mismatch, return True.
  (An empty or all-symbol string never compares anything, so it is True.)
- This skips the junk in place, so no cleaned copy of the string is needed.

Time:  O(n) - each pointer only moves one way
Space: O(1) - just two pointers
"""


class Solution(object):
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True


# --- Solved example --------------------------------------------------------
# Input: s = "Ab,a"   (indices: 0 'A', 1 'b', 2 ',', 3 'a')
#
# l=0 'A', r=3 'a': both alphanumeric, 'a' == 'a'  -> l=1, r=2
# l=1 'b', r=2 ',': right is not alphanumeric      -> r=1
# l=1, r=1: left < right is false, stop
#
# Output: True   (cleaned text is "aba")
#
# Mismatch case: s = "race a car"
# cleaned text "raceacar": r==r, a==a, c==c, then e vs a differ -> False

if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome("A man, a plan, a canal: Panama"))  # True
    print(s.isPalindrome("race a car"))                      # False
    print(s.isPalindrome(" "))                               # True
