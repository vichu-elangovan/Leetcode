"""
49. Group Anagrams  (Medium)
https://leetcode.com/problems/group-anagrams/

Approach
--------
Group the words that are anagrams of each other.
- Two words are anagrams exactly when their sorted letters are the same.
  So the sorted word is a canonical key: "eat", "tea", "ate" all give "aet".
- Walk through the words. For each one, build its key with
  "".join(sorted(word)) (a string, because a list can't be a dict key).
- Store the word in a dictionary: key -> list of words with that key.
- Return all the lists (the dictionary values).
- Faster key option: a tuple of 26 letter counts, which is O(k) per word
  instead of O(k log k).

Time:  O(n * k log k) - n words, each sorted (k = longest word)
Space: O(n * k) - the dictionary stores every word
"""


class Solution(object):
    def groupAnagrams(self, strs):
        groups = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())


# --- Solved example --------------------------------------------------------
# Input: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
#
# "eat" -> key "aet" -> groups = {aet: [eat]}
# "tea" -> key "aet" -> groups = {aet: [eat, tea]}
# "tan" -> key "ant" -> groups = {aet: [eat, tea], ant: [tan]}
# "ate" -> key "aet" -> groups = {aet: [eat, tea, ate], ant: [tan]}
# "nat" -> key "ant" -> groups = {aet: [eat, tea, ate], ant: [tan, nat]}
# "bat" -> key "abt" -> groups = {aet: [...], ant: [...], abt: [bat]}
#
# Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
# (the order of the groups does not matter)

if __name__ == "__main__":
    s = Solution()
    print(s.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(s.groupAnagrams([""]))       # [['']]
    print(s.groupAnagrams(["a"]))      # [['a']]
