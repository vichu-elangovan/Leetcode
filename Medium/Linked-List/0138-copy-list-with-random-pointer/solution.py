"""
138. Copy List with Random Pointer  (Medium)
https://leetcode.com/problems/copy-list-with-random-pointer/

Approach
--------
Each node has a next pointer and a random pointer (to any node or None).
Make a deep copy: all-new nodes with the same structure.
The problem: random may point to a node that has not been copied yet.
Solve it with two passes and a hash map (original node -> its copy):
- Pass 1: walk the list and create a copy of every node (value only).
  Store mp[original] = copy.
- Pass 2: walk again and wire the copies:
    mp[curr].next   = mp.get(curr.next)
    mp[curr].random = mp.get(curr.random)
- Use .get, not [...]: next and random can be None, and None is not a
  key in the map. get(None) returns None, which is the right answer.
- Return the copy of the head.
- Follow-up for O(1) space: weave each copy right after its original,
  set the random pointers, then split the two lists apart.

Time:  O(n) - two passes
Space: O(n) - the map holds one entry per node
"""

# Definition for a Node (provided by LeetCode).
# class Node:
#     def __init__(self, x, next=None, random=None):
#         self.val = int(x)
#         self.next = next
#         self.random = random


class Solution:
    def copyRandomList(self, head):
        if not head:
            return None

        mp = {}

        curr = head
        while curr:
            mp[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            mp[curr].next = mp.get(curr.next)
            mp[curr].random = mp.get(curr.random)
            curr = curr.next

        return mp[head]


# --- Solved example --------------------------------------------------------
# Input: head = [[7, null], [13, 0], [11, 4], [10, 2], [1, 0]]
# Each pair is [value, index of the random target].
# Nodes: A(7) -> B(13) -> C(11) -> D(10) -> E(1)
# random: A -> None, B -> A, C -> E, D -> C, E -> A
#
# Pass 1: mp = {A: A', B: B', C: C', D: D', E: E'}   (copies, no links yet)
#
# Pass 2:
#   A': next = mp.get(B) = B',  random = mp.get(None) = None
#   B': next = mp.get(C) = C',  random = mp.get(A)    = A'
#   C': next = mp.get(D) = D',  random = mp.get(E)    = E'
#   D': next = mp.get(E) = E',  random = mp.get(C)    = C'
#   E': next = mp.get(None) = None, random = mp.get(A) = A'
#
# Output: [[7, null], [13, 0], [11, 4], [10, 2], [1, 0]]
# (same shape, but every node is a brand-new object)

if __name__ == "__main__":
    class Node:
        def __init__(self, x, next=None, random=None):
            self.val = int(x)
            self.next = next
            self.random = random

    # Build [[7,null],[13,0],[11,4],[10,2],[1,0]]
    nodes = [Node(v) for v in (7, 13, 11, 10, 1)]
    for i in range(4):
        nodes[i].next = nodes[i + 1]
    for i, r in enumerate([None, 0, 4, 2, 0]):
        nodes[i].random = nodes[r] if r is not None else None

    copy = Solution().copyRandomList(nodes[0])

    # Read the copy back as [value, random index] pairs
    order = []
    node = copy
    while node:
        order.append(node)
        node = node.next
    result = []
    for n in order:
        idx = order.index(n.random) if n.random else None
        result.append([n.val, idx])
    print(result)                        # [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    print(copy is nodes[0])              # False (it is a new object)
