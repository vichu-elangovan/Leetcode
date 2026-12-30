"""
1832. Check if the Sentence Is Pangram  (Easy)
https://leetcode.com/problems/check-if-the-sentence-is-pangram/

A pangram contains every letter of the English alphabet at least once.
The sentence has only lowercase English letters.

Method 1: dictionary of seen letters
------------------------------------
- Walk through the sentence and record every letter in a dictionary.
- Then check each of the 26 letters of the alphabet: if one is missing,
  return False. If all are present, return True.
- Works even if the sentence had other characters, because we look for
  the alphabet letters one by one.
Time:  O(n) - one pass, then 26 lookups
Space: O(1) - at most 26 letters stored

Method 2: set size (one line)
-----------------------------
- A set keeps only distinct characters. Since the sentence has only
  lowercase letters, exactly 26 distinct characters means every letter
  appears.
- Only valid because of that guarantee (spaces or symbols would break it).
Time:  O(n)
Space: O(1)
"""


class Solution(object):
    # Method 1: dictionary
    def checkIfPangram(self, sentence):
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        seen = {}

        for char in sentence:
            seen[char] = 1

        for ch in alphabet:
            if ch not in seen:
                return False

        return True

    # Method 2: set size
    def checkIfPangramSet(self, sentence):
        return len(set(sentence)) == 26


# --- Solved example --------------------------------------------------------
# Input: sentence = "thequickbrownfoxjumpsoverthelazydog"
#
# Method 1:
# seen after the pass: t, h, e, q, u, i, c, k, b, r, o, w, n, f, x, j,
#                      m, p, s, v, l, a, z, y, d, g   (26 letters)
# check a ... z: every letter is in seen -> True
#
# Method 2:
# len(set(sentence)) = 26 -> True
#
# Output: True
#
# Missing-letter case: sentence = "leetcode"
# seen = {l, e, t, c, o, d}. Checking the alphabet: 'a' is not in seen
# -> return False.
# Method 2: len(set("leetcode")) = 6, not 26 -> False
#
# Output: False

if __name__ == "__main__":
    s = Solution()
    print(s.checkIfPangram("thequickbrownfoxjumpsoverthelazydog"))     # True
    print(s.checkIfPangram("leetcode"))                                # False
    print(s.checkIfPangramSet("thequickbrownfoxjumpsoverthelazydog"))  # True
    print(s.checkIfPangramSet("leetcode"))                             # False
