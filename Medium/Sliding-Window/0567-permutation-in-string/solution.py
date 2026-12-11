Medium/Sliding-Window/0567-permutation-in-string/solution.py"""
567. Permutation in String  (Medium)
https://leetcode.com/problems/permutation-in-string/

Approach
--------
s2 contains a permutation of s1 exactly when some substring of s2 of
length k = len(s1) has the same letter counts as s1.
- Count the letters of s1 once (s1_count).
- Slide a window of size k over s2, keeping window_count:
    add the letter entering on the right
    once the window is longer than k, remove the letter leaving on the left
- When a count drops to 0, delete the key. Otherwise {'a': 0} would not
  equal {} and valid windows would be missed.
- If window_count == s1_count at any point, return True.
- If s1 is longer than s2, no window fits: return False immediately.

Time:  O(n * 26) = O(n) - one pass, each dict comparison is at most 26 keys
Space: O(1) - the two dicts hold at most 26 letters each
"""


class Solution:
    def checkInclusion(self, s1, s2):
        if len(s1) > len(s2):
            return False

        s1_count = {}
        window_count = {}

        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        k = len(s1)

        for i in range(len(s2)):
            char = s2[i]
            window_count[char] = window_count.get(char, 0) + 1

            if i >= k:
                old_char = s2[i - k]
                window_count[old_char] -= 1

                if window_count[old_char] == 0:
                    del window_count[old_char]

            if window_count == s1_count:
                return True

        return False


# --- Solved example --------------------------------------------------------
# Input: s1 = "ab", s2 = "eidbaooo"
# s1_count = {a:1, b:1}, k = 2
#
# i=0 'e': window {e:1}              -> not equal
# i=1 'i': window {e:1, i:1}         -> not equal
# i=2 'd': add d, remove 'e'         -> {i:1, d:1}  not equal
# i=3 'b': add b, remove 'i'         -> {d:1, b:1}  not equal
# i=4 'a': add a, remove 'd'         -> {b:1, a:1}  equal to s1_count!
#
# Output: True   (the window "ba" is a permutation of "ab")

if __name__ == "__main__":
    s = Solution()
    print(s.checkInclusion("ab", "eidbaooo"))   # True
    print(s.checkInclusion("ab", "eidboaoo"))   # False
    print(s.checkInclusion("adc", "dcda"))      # True
