"""
110. Balanced Binary Tree  (Easy)
https://leetcode.com/problems/balanced-binary-tree/

Approach
--------
A tree is height-balanced if, for EVERY node, the heights of its left and
right subtrees differ by at most 1.
Checking each node separately recomputes heights over and over (O(n^2)
on a chain). Instead, do both jobs in one bottom-up pass:
- height(node) returns the real height of the subtree if it is balanced,
  or -1 if some node inside it is unbalanced.
- Empty tree: height 0.
- Get the left height. If it is -1, return -1 at once.
- Get the right height. If it is -1, return -1 at once.
- If abs(left - right) > 1, this node is unbalanced: return -1.
- Otherwise return the real height: 1 + max(left, right).
- The tree is balanced exactly when height(root) is not -1.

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
    def isBalanced(self, root):
        def height(node):
            if not node:
                return 0

            left = height(node.left)
            if left == -1:
                return -1

            right = height(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return 1 + max(left, right)

        return height(root) != -1


# --- Solved example --------------------------------------------------------
# Input: root = [3, 9, 20, null, null, 15, 7]
#
#         3
#        / \
#       9   20
#          /  \
#         15   7
#
# height(9):  left 0, right 0, difference 0 -> returns 1
# height(15): left 0, right 0               -> returns 1
# height(7):  left 0, right 0               -> returns 1
# height(20): left 1, right 1, difference 0 -> returns 2
# height(3):  left 1, right 2, difference 1 (not > 1) -> returns 3
# 3 != -1 -> True
#
# Output: True
#
# Unbalanced case: root = [1, 2, null, 3]   (a chain 1 -> 2 -> 3 going left)
# height(3): returns 1
# height(2): left 1, right 0, difference 1 -> returns 2
# height(1): left 2, right 0, difference 2 > 1 -> returns -1
#
# Output: False

if __name__ == "__main__":
    class TreeNode(object):
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    s = Solution()

    # [3, 9, 20, null, null, 15, 7]
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(s.isBalanced(root))   # True

    # [1, 2, null, 3]
    root = TreeNode(1, TreeNode(2, TreeNode(3)))
    print(s.isBalanced(root))   # False

    print(s.isBalanced(None))   # True
