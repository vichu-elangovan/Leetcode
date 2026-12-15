"""
424. Longest Repeating Character Replacement  (Medium)
https://leetcode.com/problems/longest-repeating-character-replacement/

Approach
--------
Find the longest substring that can be turned into one repeated letter
using at most k replacements.
- For a window, the best plan is to keep its most frequent letter and
  replace everything else. Replacements needed =
      window_length - max_freq
- The window is valid when window_length - max_freq <= k.
- Grow the window with right. Count the new letter and update max_freq.
- While the window is invalid, drop the left letter and move left forward.
- max_freq is never decreased when letters leave. It may be stale, but
  that is safe: the answer only grows when a letter reaches a new record
  count, and max_freq only goes up at those moments.
- Keep the maximum window length seen.

Time:  O(n) - right and left each only move forward
Space: O(1) - at most 26 letters in the dictionary
"""


class Solution(object):
    def characterReplacement(self, s, k):
        char_count = {}
        left = 0
        max_freq = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]
            char_count[char] = char_count.get(char, 0) + 1

            max_freq = max(max_freq, char_count[char])

            window_length = right - left + 1

            while window_length - max_freq > k:
                left_char = s[left]
                char_count[left_char] -= 1
                left += 1

                window_length = right - left + 1

            max_length = max(max_length, window_length)

        return max_length


# --- Solved example --------------------------------------------------------
# Input: s = "AABABBA", k = 1
#
# r=0 'A': A=1, max_freq=1, len 1, 1-1=0 ok          max 1
# r=1 'A': A=2, max_freq=2, len 2, 2-2=0 ok          max 2
# r=2 'B': B=1, max_freq=2, len 3, 3-2=1 ok          max 3
# r=3 'A': A=3, max_freq=3, len 4, 4-3=1 ok          max 4
# r=4 'B': B=2, max_freq=3, len 5, 5-3=2 > 1 -> shrink:
#          drop s[0]='A' (A=2), left=1, len 4, 4-3=1 ok   max 4
# r=5 'B': B=3, max_freq=3, len 5, 5-3=2 > 1 -> shrink:
#          drop s[1]='A' (A=1), left=2, len 4, 1 ok       max 4
# r=6 'A': A=2, max_freq=3, len 5, 5-3=2 > 1 -> shrink:
#          drop s[2]='B' (B=2), left=3, len 4, 1 ok       max 4
#
# Output: 4

if __name__ == "__main__":
    s = Solution()
    print(s.characterReplacement("ABAB", 2))      # 4
    print(s.characterReplacement("AABABBA", 1))   # 4
    print(s.characterReplacement("AAAA", 0))      # 4
