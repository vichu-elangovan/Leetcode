"""
2108. Find First Palindromic String in the Array  (Easy)
https://leetcode.com/problems/find-first-palindromic-string-in-the-array/

Approach
--------
Return the first word that is a palindrome, or "" if there is none.
- Go through the words in order. For each word, use two pointers
  (left at the start, right at the end) and compare inward.
- If the two letters match, move both inward. On a mismatch, stop
  (break): this word is not a palindrome.
- After the loop, if left >= right, the pointers met or crossed
  without a mismatch: the word is a palindrome, return it.
  (A one-letter word never enters the loop, so it counts too.)
- If no word qualifies, return "".
- Shortcut: word == word[::-1], which builds a reversed copy.

Time:  O(total characters) - each word is scanned at most once
Space: O(1) - only two pointers
"""


class Solution(object):
    def firstPalindrome(self, words):
        for word in words:
            left, right = 0, len(word) - 1

            while left < right:
                if word[left] == word[right]:
                    left += 1
                    right -= 1
                else:
                    break

            if left >= right:
                return word

        return ""


# --- Solved example --------------------------------------------------------
# Input: words = ["abc", "car", "ada", "racecar", "cool"]
#
# "abc": a vs c differ -> break at left=0, right=2. 0 >= 2? No.
# "car": c vs r differ -> break at left=0, right=2. 0 >= 2? No.
# "ada": a == a -> left=1, right=1. Loop ends. 1 >= 1? Yes -> return "ada"
#
# Output: "ada"   ("racecar" is also a palindrome, but "ada" comes first)
#
# No palindrome: words = ["def", "ghi"]
# "def": d vs f differ -> not a palindrome
# "ghi": g vs i differ -> not a palindrome
# Loop ends -> return ""
#
# Output: ""

if __name__ == "__main__":
    s = Solution()
    print(s.firstPalindrome(["abc", "car", "ada", "racecar", "cool"]))  # ada
    print(s.firstPalindrome(["notapalindrome", "racecar"]))             # racecar
    print(repr(s.firstPalindrome(["def", "ghi"])))                      # ''
