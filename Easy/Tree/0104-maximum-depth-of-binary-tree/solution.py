"""
104. Maximum Depth of Binary Tree  (Easy)
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Approach
--------
The depth is the number of nodes along the longest path from the root
down to a leaf.
- An empty tree has depth 0 (base case, it also stops the recursion).
- Otherwise the depth is 1 (this node) plus the deeper of the two subtrees:
    1 + max(depth of left, depth of right)
- Recursion solves each subtree the same way.
- Alternative: BFS with a queue, counting the levels (no deep recursion).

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
    def maxDepth(self, root):
        if not root:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)


# --- Solved example --------------------------------------------------------
# Input: root = [3, 9, 20, null, null, 15, 7]
#
#         3
#        / \
#       9   20
#          /  \
#         15   7
#
# maxDepth(9):  left 0, right 0 -> 1 + 0 = 1
# maxDepth(15): left 0, right 0 -> 1
# maxDepth(7):  left 0, right 0 -> 1
# maxDepth(20): left 1, right 1 -> 1 + 1 = 2
# maxDepth(3):  left 1, right 2 -> 1 + 2 = 3
#
# Output: 3
#
# Empty tree: root = None -> 0
# Single node: root = [1] -> 1 + max(0, 0) = 1

if __name__ == "__main__":
    class TreeNode(object):
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    s = Solution()

    # [3, 9, 20, null, null, 15, 7]
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(s.maxDepth(root))   # 3

    # [1, null, 2]
    root = TreeNode(1, None, TreeNode(2))
    print(s.maxDepth(root))   # 2

    print(s.maxDepth(None))   # 0
