"""
3. Longest Substring Without Repeating Characters  (Medium)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Approach
--------
Find the longest substring with no repeated characters, using a window
[left .. right] that always contains unique characters.
- char_index remembers the LAST index where each character appeared.
- right moves forward one character at a time.
- If s[right] already appeared INSIDE the window (its last index is
  >= left), the window now has a duplicate. Jump left to just after that
  earlier occurrence: left = last_index + 1.
- The check "last_index >= left" ignores stale entries for characters
  that already left the window.
- Update char_index[char] = right, then the window length is
  right - left + 1. Keep the maximum.

Time:  O(n) - right and left each only move forward
Space: O(min(n, alphabet size)) - the dictionary
"""


class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_index = {}
        max_length = 0
        left = 0

        for right in range(len(s)):
            char = s[right]

            if char in char_index and char_index[char] >= left:
                left = char_index[char] + 1

            char_index[char] = right

            window_length = right - left + 1
            max_length = max(max_length, window_length)

        return max_length


# --- Solved example --------------------------------------------------------
# Input: s = "abcabcbb"
# left = 0, max_length = 0
#
# r=0 'a': new.                      window "a"   len 1, max 1
# r=1 'b': new.                      window "ab"  len 2, max 2
# r=2 'c': new.                      window "abc" len 3, max 3
# r=3 'a': last index 0 >= left 0 -> left = 1.   window "bca" len 3
# r=4 'b': last index 1 >= left 1 -> left = 2.   window "cab" len 3
# r=5 'c': last index 2 >= left 2 -> left = 3.   window "abc" len 3
# r=6 'b': last index 4 >= left 3 -> left = 5.   window "cb"  len 2
# r=7 'b': last index 6 >= left 5 -> left = 7.   window "b"   len 1
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 3
    print(s.lengthOfLongestSubstring("bbbbb"))     # 1
    print(s.lengthOfLongestSubstring("pwwkew"))    # 3
    print(s.lengthOfLongestSubstring("abba"))      # 2
