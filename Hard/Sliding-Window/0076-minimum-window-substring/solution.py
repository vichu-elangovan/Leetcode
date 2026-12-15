"""
76. Minimum Window Substring  (Hard)
https://leetcode.com/problems/minimum-window-substring/

Approach
--------
Find the shortest substring of s that contains every character of t,
including duplicates (t = "AAB" needs two A's and one B).
- need: how many of each letter t requires.
- window: how many of each letter the current window [left .. right] has.
- required = number of DISTINCT letters in t.
  have     = number of distinct letters whose window count already
             meets the need.
- Grow with right. When window[char] reaches need[char] exactly, one more
  letter is satisfied: have += 1.
- While have == required, the window is valid:
    record it if it is shorter than the best so far,
    then drop s[left]. If that letter's count falls below its need,
    the window is no longer valid: have -= 1.
    Move left forward and keep shrinking while still valid.
- Comparing have with required is O(1), so we never compare dictionaries.
- If no window was ever valid, result stays "".

Time:  O(n + m) - right and left each move forward once, m = len(t)
Space: O(m) - the dictionaries hold only letters of s and t
"""


class Solution(object):
    def minWindow(self, s, t):
        if not s or not t:
            return ""

        need = {}

        for char in t:
            need[char] = need.get(char, 0) + 1

        window = {}
        left = 0

        have = 0
        required = len(need)

        min_length = float('inf')
        result = ""

        for right in range(len(s)):
            char = s[right]

            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == required:
                window_length = right - left + 1

                if window_length < min_length:
                    min_length = window_length
                    result = s[left:right + 1]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        return result


# --- Solved example --------------------------------------------------------
# Input: s = "ADOBECODEBANC", t = "ABC"
# need = {A:1, B:1, C:1}, required = 3
#
# r=0..5 ("ADOBEC"): A, then B, then C all reach their need -> have = 3.
#   Window [0..5] "ADOBEC", len 6 -> best = "ADOBEC".
#   Drop 'A' -> window[A]=0 < 1 -> have = 2, left = 1.
# r=6..9: adds O, D, E, B. Extra B is not counted (2 != 1). have stays 2.
# r=10 'A': window[A]=1 -> have = 3.
#   Shrink from left=1: drop D, O, B (spare copy, have stays 3), E.
#   Window [5..10] "CODEBA" len 6, not shorter than 6. Drop 'C' -> have = 2.
# r=11 'N': nothing changes.
# r=12 'C': window[C]=1 -> have = 3.
#   Window [6..12] len 7, [7..12] len 6: not shorter.
#   Window [8..12] "EBANC" len 5 -> best = "EBANC".
#   Window [9..12] "BANC"  len 4 -> best = "BANC".
#   Drop 'B' -> have = 2, stop.
#
# Output: "BANC"

if __name__ == "__main__":
    s = Solution()
    print(s.minWindow("ADOBECODEBANC", "ABC"))  # BANC
    print(s.minWindow("a", "a"))                # a
    print(s.minWindow("a", "aa"))               # "" (empty string)
