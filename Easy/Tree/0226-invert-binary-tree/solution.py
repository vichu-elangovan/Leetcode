"""
226. Invert Binary Tree  (Easy)
https://leetcode.com/problems/invert-binary-tree/

Approach
--------
Mirror the tree: swap the left and right children of EVERY node.
- An empty tree (or a missing child) returns None. This base case ends
  each branch of the recursion.
- For a real node, swap its two children: root.left, root.right =
  root.right, root.left.
- Then invert each of the two subtrees the same way.
- Return root. The tree is changed in place.
- Swapping before or after the recursive calls both work: every node
  is swapped exactly once either way.

Time:  O(n) - every node is visited once
Space: O(h) - recursion stack, h = tree height (O(n) worst case, a chain)
"""

# Definition for a binary tree node (provided by LeetCode).
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def invertTree(self, root):
        if not root:
            return None

        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


# --- Solved example --------------------------------------------------------
# Input: root = [4, 2, 7, 1, 3, 6, 9]
#
#         4                 4
#       /   \             /   \
#      2     7    -->    7     2
#     / \   / \         / \   / \
#    1   3 6   9       9   6 3   1
#
# invert(4): swap children (2, 7) -> (7, 2)
#   invert(7): swap children (6, 9) -> (9, 6)
#     invert(9): no children, swapping None with None changes nothing
#     invert(6): same
#   invert(2): swap children (1, 3) -> (3, 1)
#     invert(3), invert(1): leaves, nothing to do
#
# Output: [4, 7, 2, 9, 6, 3, 1]

if __name__ == "__main__":
    class TreeNode(object):
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    def preorder(node):
        if not node:
            return []
        return [node.val] + preorder(node.left) + preorder(node.right)

    s = Solution()

    # [4, 2, 7, 1, 3, 6, 9]
    root = TreeNode(4,
                    TreeNode(2, TreeNode(1), TreeNode(3)),
                    TreeNode(7, TreeNode(6), TreeNode(9)))
    print(preorder(s.invertTree(root)))   # [4, 7, 9, 6, 2, 3, 1]

    # [2, 1, 3]
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    print(preorder(s.invertTree(root)))   # [2, 3, 1]

    print(s.invertTree(None))             # None
