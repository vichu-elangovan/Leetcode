"""
2114. Maximum Number of Words Found in Sentences  (Easy)
https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/

Approach
--------
Return the largest number of words in any single sentence.
- Words are separated by exactly ONE space, with no leading or trailing
  spaces. So a sentence with k spaces has exactly k + 1 words.
- Count the spaces of each sentence with str.count(' ') and keep the
  maximum. Add 1 once at the end.
- No splitting needed, so no lists of words are created.
- Alternative: max(len(s.split()) for s in sentences). It also copes
  with messy spacing, but it builds a list per sentence.

Time:  O(total characters) - each sentence is scanned once
Space: O(1) - a few variables
"""


class Solution(object):
    def mostWordsFound(self, sentences):
        max_spaces = 0

        for sentence in sentences:
            spaces = sentence.count(' ')
            max_spaces = max(max_spaces, spaces)

        return max_spaces + 1


# --- Solved example --------------------------------------------------------
# Input: sentences = ["alice and bob love leetcode",
#                     "i think so too",
#                     "this is great thanks very much"]
#
# "alice and bob love leetcode"      -> 4 spaces, max_spaces = 4
# "i think so too"                   -> 3 spaces, max_spaces stays 4
# "this is great thanks very much"   -> 5 spaces, max_spaces = 5
#
# Return 5 + 1 = 6 words
#
# Output: 6

if __name__ == "__main__":
    s = Solution()
    print(s.mostWordsFound(["alice and bob love leetcode",
                            "i think so too",
                            "this is great thanks very much"]))   # 6
    print(s.mostWordsFound(["please wait", "continue to fight",
                            "continue to win"]))                  # 3
    print(s.mostWordsFound(["hello"]))                            # 1
