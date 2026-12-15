"""
438. Find All Anagrams in a String  (Medium)
https://leetcode.com/problems/find-all-anagrams-in-a-string/

Approach
--------
Return the start index of every substring of s that is an anagram of p.
An anagram has the same letter counts and the same length k = len(p).
- Count the letters of p once (need).
- Slide a window over s, keeping window counts:
    add the letter entering on the right
    if the window is longer than k, remove the letter leaving on the left
    and move left forward (one removal is enough, since the window grows
    by one letter per step)
- When a count drops to 0, delete the key. Otherwise {'a': 0} would not
  equal {} and valid windows would be missed.
- If window == need, the window starting at left is an anagram:
  append left to the result.
- If p is longer than s, no window fits: return [].

Time:  O(n * 26) = O(n) - one pass, each dict comparison is at most 26 keys
Space: O(1) - the dictionaries hold at most 26 letters each
"""


class Solution(object):
    def findAnagrams(self, s, p):
        if len(p) > len(s):
            return []

        need = {}
        window = {}

        for char in p:
            need[char] = need.get(char, 0) + 1

        result = []
        left = 0
        k = len(p)

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            if right - left + 1 > k:
                left_char = s[left]
                window[left_char] -= 1

                if window[left_char] == 0:
                    del window[left_char]

                left += 1

            if window == need:
                result.append(left)

        return result


# --- Solved example --------------------------------------------------------
# Input: s = "cbaebabacd", p = "abc"
# need = {a:1, b:1, c:1}, k = 3
#
# r=0 'c': window "c"                   not equal
# r=1 'b': window "cb"                  not equal
# r=2 'a': window "cba" == need         -> append left=0
# r=3 'e': drop 'c', left=1, "bae"      not equal
# r=4 'b': drop 'b', left=2, "aeb"      not equal
# r=5 'a': drop 'a', left=3, "eba"      not equal
# r=6 'b': drop 'e', left=4, "bab"      not equal
# r=7 'a': drop 'b', left=5, "aba"      not equal
# r=8 'c': drop 'a', left=6, "bac" == need -> append left=6
# r=9 'd': drop 'b', left=7, "acd"      not equal
#
# Output: [0, 6]

if __name__ == "__main__":
    s = Solution()
    print(s.findAnagrams("cbaebabacd", "abc"))  # [0, 6]
    print(s.findAnagrams("abab", "ab"))         # [0, 1, 2]
    print(s.findAnagrams("a", "ab"))            # []
