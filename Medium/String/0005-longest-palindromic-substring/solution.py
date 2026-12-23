"""
5. Longest Palindromic Substring  (Medium)
https://leetcode.com/problems/longest-palindromic-substring/

Approach
--------
Find the longest substring that reads the same forwards and backwards.
Every palindrome mirrors around a center, so try every center and expand
outward while the two ends match (expand around center).
- There are 2n - 1 centers: n single letters (odd length, like "aba")
  and n - 1 gaps between two letters (even length, like "abba").
- expandAroundCenter(left, right) moves left down and right up while
  s[left] == s[right]. When it stops, both pointers went one step too
  far, so the palindrome length is right - left - 1.
- For each i, expand from (i, i) for odd and (i, i + 1) for even, and
  take the larger length.
- If it beats the best so far, record the start index:
  start = i - (length - 1) // 2
  (works for both odd and even lengths).
- Return s[start : start + maxLen].

Time:  O(n^2) - n centers, each expansion can take up to O(n)
Space: O(1) - only a few variables
"""


class Solution(object):
    def longestPalindrome(self, s):
        if not s:
            return ""

        start = 0
        maxLen = 0

        for i in range(len(s)):
            # Odd-length palindrome
            len1 = self.expandAroundCenter(s, i, i)

            # Even-length palindrome
            len2 = self.expandAroundCenter(s, i, i + 1)

            length = max(len1, len2)

            if length > maxLen:
                maxLen = length
                start = i - (length - 1) // 2

        return s[start:start + maxLen]

    def expandAroundCenter(self, s, left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1

        return right - left - 1


# --- Solved example --------------------------------------------------------
# Input: s = "babad"
#
# i=0: odd  (0,0): "b", length 1.  even (0,1): b vs a, length 0.
#      length 1 > 0 -> maxLen=1, start=0
# i=1: odd  (1,1): a, then b==b -> "bab", length 3.  even (1,2): a vs b, 0.
#      length 3 > 1 -> maxLen=3, start = 1 - (3-1)//2 = 0
# i=2: odd  (2,2): b, then a==a -> "aba", length 3.  even (2,3): b vs a, 0.
#      length 3 is not > 3, keep the first one
# i=3: odd length 1, even length 0
# i=4: odd length 1, even length 0
#
# Output: "bab"   ("aba" is also valid)
#
# Even-length case: s = "cbbd"
# i=1: even (1,2): b==b, then c vs d stops -> length 2.
#      start = 1 - (2-1)//2 = 1 -> s[1:3] = "bb"
#
# Output: "bb"

if __name__ == "__main__":
    s = Solution()
    print(s.longestPalindrome("babad"))  # bab
    print(s.longestPalindrome("cbbd"))   # bb
    print(s.longestPalindrome("a"))      # a
