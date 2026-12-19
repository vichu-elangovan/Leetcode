"""
383. Ransom Note  (Easy)
https://leetcode.com/problems/ransom-note/

Approach
--------
Can ransomNote be built from the letters of magazine, using each
magazine letter at most once?
- Count how many times each letter is needed by ransomNote (seen).
- Go through magazine and subtract one for each letter it provides.
- Afterwards, a value above 0 means the note needed more of that letter
  than the magazine had: return False.
- Letters that only appear in the magazine go negative, which is fine.
- If no value is above 0, every needed letter was covered: return True.

Time:  O(n + m) - one pass over each string, plus at most 26 values to check
Space: O(1) - at most 26 different letters in the dictionary
"""


class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        seen = {}

        for ch in ransomNote:
            seen[ch] = seen.get(ch, 0) + 1

        for ch in magazine:
            seen[ch] = seen.get(ch, 0) - 1

        for value in seen.values():
            if value > 0:
                return False

        return True


# --- Solved example --------------------------------------------------------
# Input: ransomNote = "aa", magazine = "aab"
#
# After counting the note:      seen = {a: 2}
# magazine 'a': a -> 1          seen = {a: 1}
# magazine 'a': a -> 0          seen = {a: 0}
# magazine 'b': b -> -1         seen = {a: 0, b: -1}
#
# Values: 0, -1 -> none above 0
#
# Output: True

if __name__ == "__main__":
    s = Solution()
    print(s.canConstruct("a", "b"))      # False
    print(s.canConstruct("aa", "ab"))    # False
    print(s.canConstruct("aa", "aab"))   # True
