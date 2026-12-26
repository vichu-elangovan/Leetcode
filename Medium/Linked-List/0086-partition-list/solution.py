"""
86. Partition List  (Medium)
https://leetcode.com/problems/partition-list/

Approach
--------
Rearrange a linked list so every node with val < x comes before every
node with val >= x, keeping the original relative order inside each part.
- Build two lists while walking the original once:
    small list: nodes with val < x
    large list: nodes with val >= x
  Each list starts with a dummy node, so adding the first node needs no
  special case. `small` and `large` always point to the current tail.
- Append each node to the right list (we relink the existing nodes, no
  copies), so the original order is kept inside each part.
- Cut the end of the large list: large.next = None. Its last node may
  still point to a node that moved to the small list, which would make
  a cycle.
- Join the lists: small.next = large_dummy.next.
- Return small_dummy.next.

Time:  O(n) - one pass
Space: O(1) - only pointers and two dummy nodes, nodes are relinked in place
"""

# Definition for singly-linked list (provided by LeetCode).
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):
    def partition(self, head, x):
        small_dummy = ListNode(0)
        large_dummy = ListNode(0)

        small = small_dummy
        large = large_dummy

        curr = head

        while curr:
            if curr.val < x:
                small.next = curr
                small = small.next
            else:
                large.next = curr
                large = large.next

            curr = curr.next

        large.next = None
        small.next = large_dummy.next

        return small_dummy.next


# --- Solved example --------------------------------------------------------
# Input: head = 1 -> 4 -> 3 -> 2 -> 5 -> 2, x = 3
#
# 1: 1 < 3 -> small list: 1
# 4: 4 >= 3 -> large list: 4
# 3: 3 >= 3 -> large list: 4 -> 3
# 2: 2 < 3 -> small list: 1 -> 2
# 5: 5 >= 3 -> large list: 4 -> 3 -> 5
# 2: 2 < 3 -> small list: 1 -> 2 -> 2
#
# large.next = None   (the 5 originally pointed to the last 2: cut it)
# small.next = large_dummy.next (the node 4)
#
# Output: 1 -> 2 -> 2 -> 4 -> 3 -> 5

if __name__ == "__main__":
    class ListNode(object):
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next

    def build(values):
        dummy = ListNode(0)
        cur = dummy
        for v in values:
            cur.next = ListNode(v)
            cur = cur.next
        return dummy.next

    def to_list(node):
        out = []
        while node:
            out.append(node.val)
            node = node.next
        return out

    s = Solution()
    print(to_list(s.partition(build([1, 4, 3, 2, 5, 2]), 3)))  # [1, 2, 2, 4, 3, 5]
    print(to_list(s.partition(build([2, 1]), 2)))              # [1, 2]
    print(to_list(s.partition(build([]), 1)))                  # []
