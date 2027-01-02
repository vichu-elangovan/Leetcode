"""
100. Same Tree  (Easy)
https://leetcode.com/problems/same-tree/

Approach
--------
Two trees are the same if they have the same structure AND the same values.
Walk both trees together (p and q are the matching nodes):
- Both empty: they match here. Return True (base case).
- Exactly one is empty, or the values differ: return False.
  The "one is empty" test must come before reading p.val / q.val, so we
  never touch None.
- Otherwise the roots match, so both the left subtrees and the right
  subtrees must match: recurse on (p.left, q.left) and (p.right, q.right).
- "and" stops at the first difference.

Time:  O(n) - at most every node is visited once
Space: O(h) - recursion stack, h = tree height (O(n) worst case, a chain)
"""

# Definition for a binary tree node (provided by LeetCode).
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def isSameTree(self, p, q):
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


# --- Solved example --------------------------------------------------------
# Input: p = [1, 2, 3], q = [1, 2, 3]
#
#     1         1
#    / \       / \
#   2   3     2   3
#
# (1, 1): both exist, values equal -> check the children
#   (2, 2): equal -> children (None, None) -> True, and (None, None) -> True
#   (3, 3): equal -> children (None, None) -> True, and (None, None) -> True
# True and True -> True
#
# Output: True
#
# Different structure: p = [1, 2], q = [1, null, 2]
#   (1, 1): equal -> check left children (2, None)
#   2 exists but None does not -> False
#
# Output: False

if __name__ == "__main__":
    class TreeNode(object):
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    s = Solution()

    # [1, 2, 3] vs [1, 2, 3]
    p = TreeNode(1, TreeNode(2), TreeNode(3))
    q = TreeNode(1, TreeNode(2), TreeNode(3))
    print(s.isSameTree(p, q))   # True

    # [1, 2] vs [1, null, 2]
    p = TreeNode(1, TreeNode(2))
    q = TreeNode(1, None, TreeNode(2))
    print(s.isSameTree(p, q))   # False

    # [1, 2, 1] vs [1, 1, 2]
    p = TreeNode(1, TreeNode(2), TreeNode(1))
    q = TreeNode(1, TreeNode(1), TreeNode(2))
    print(s.isSameTree(p, q))   # False

    print(s.isSameTree(None, None))   # True
