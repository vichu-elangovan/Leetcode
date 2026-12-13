
"""
1456. Maximum Number of Vowels in a Substring of Given Length  (Medium)
https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/

Approach
--------
Find the maximum number of vowels in any substring of length k.
- Count the vowels in the first k characters: that is the first window.
- Slide the window one step right at a time:
    if the character leaving (s[i - k]) is a vowel, subtract 1
    if the character entering (s[i]) is a vowel, add 1
  The two checks are independent, so a vowel leaving and a vowel
  entering cancel out correctly.
- Track the maximum count seen.

Time:  O(n) - one pass, O(1) per step
Space: O(1) - only a counter (the vowel string has a fixed size of 5)
"""


class Solution:
    def maxVowels(self, s, k):
        vowels = "aeiou"

        vowel_count = 0

        # Count vowels in the first window
        for i in range(k):
            if s[i] in vowels:
                vowel_count += 1

        max_count = vowel_count

        # Slide the window
        for i in range(k, len(s)):
            if s[i - k] in vowels:
                vowel_count -= 1

            if s[i] in vowels:
                vowel_count += 1

            max_count = max(max_count, vowel_count)

        return max_count


# --- Solved example --------------------------------------------------------
# Input: s = "abciiidef", k = 3
#
# First window "abc": vowels = 1 (a), max_count = 1
#
# i=3: remove 'a' (-1), add 'i' (+1) -> 1  ("bci")  max 1
# i=4: remove 'b',      add 'i' (+1) -> 2  ("cii")  max 2
# i=5: remove 'c',      add 'i' (+1) -> 3  ("iii")  max 3
# i=6: remove 'i' (-1), add 'd'      -> 2  ("iid")  max 3
# i=7: remove 'i' (-1), add 'e' (+1) -> 2  ("ide")  max 3
# i=8: remove 'i' (-1), add 'f'      -> 1  ("def")  max 3
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.maxVowels("abciiidef", 3))  # 3
    print(s.maxVowels("aeiou", 2))      # 2
    print(s.maxVowels("leetcode", 3))   # 2
