"""
101. Symmetric Tree  (Easy)
https://leetcode.com/problems/symmetric-tree/

Approach
--------
A tree is symmetric if its left subtree is a MIRROR of its right subtree.
Compare nodes in pairs (left, right), starting with the root's two children.
- Use a queue of pairs still to be compared.
- For each pair:
    both empty: this pair matches, continue.
    only one empty, or the values differ: return False.
    (this test must come before reading .val, so None is never touched)
- If the pair matches, queue its children CROSSED:
    (left.left,  right.right)  the two outer nodes
    (left.right, right.left)   the two inner nodes
  Pairing left.left with right.left would test for a same tree (100),
  not a mirror.
- If the queue empties without a mismatch, the tree is symmetric.
- An empty tree is symmetric.
- A recursive version does the same with isMirror(a, b).

Time:  O(n) - each node is in at most one pair
Space: O(w) - the queue, w = widest level of the tree
"""

from collections import deque

# Definition for a binary tree node (provided by LeetCode).
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def isSymmetric(self, root):
        if not root:
            return True

        queue = deque([(root.left, root.right)])

        while queue:
            left, right = queue.popleft()

            if not left and not right:
                continue

            if not left or not right or left.val != right.val:
                return False

            queue.append((left.left, right.right))
            queue.append((left.right, right.left))

        return True

    # Recursive version: the same idea, using the call stack
    def isSymmetricRecursive(self, root):
        def is_mirror(a, b):
            if not a and not b:
                return True
            if not a or not b or a.val != b.val:
                return False
            return is_mirror(a.left, b.right) and is_mirror(a.right, b.left)

        return is_mirror(root.left, root.right) if root else True


# --- Solved example --------------------------------------------------------
# Input: root = [1, 2, 2, 3, 4, 4, 3]
#
#         1
#        / \
#       2   2
#      / \ / \
#     3  4 4  3
#
# queue = [(2, 2)]
# pair (2, 2): values equal -> push (3, 3) outer, (4, 4) inner
# pair (3, 3): values equal -> push (None, None) twice
# pair (4, 4): values equal -> push (None, None) twice
# the (None, None) pairs: both empty -> continue
# queue empty -> True
#
# Output: True
#
# Asymmetric: root = [1, 2, 2, null, 3, null, 3]
# pair (2, 2): equal -> push (None, 3) outer, (3, None) inner
# pair (None, 3): only one is empty -> False
#
# Output: False

if __name__ == "__main__":
    class TreeNode(object):
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    s = Solution()

    # [1, 2, 2, 3, 4, 4, 3]
    root = TreeNode(1,
                    TreeNode(2, TreeNode(3), TreeNode(4)),
                    TreeNode(2, TreeNode(4), TreeNode(3)))
    print(s.isSymmetric(root))            # True
    print(s.isSymmetricRecursive(root))   # True

    # [1, 2, 2, null, 3, null, 3]
    root = TreeNode(1,
                    TreeNode(2, None, TreeNode(3)),
                    TreeNode(2, None, TreeNode(3)))
    print(s.isSymmetric(root))            # False
    print(s.isSymmetricRecursive(root))   # False

    print(s.isSymmetric(None))            # True
