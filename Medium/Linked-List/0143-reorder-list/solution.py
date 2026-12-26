"""
143. Reorder List  (Medium)
https://leetcode.com/problems/reorder-list/

Approach
--------
Reorder L0 -> L1 -> ... -> Ln-1 -> Ln into
L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...  in place.
Three steps, each one a problem we already know:
1. Find the middle with slow and fast pointers. Stopping when
   fast.next.next is missing leaves slow at the END of the first half,
   so for an odd length the first half keeps the extra middle node.
2. Reverse the second half (slow.next onward), after cutting the list
   with slow.next = None so the first half no longer points into it.
3. Merge: take one node from the first half, then one from the reversed
   second half, alternating. Save both next pointers (t1, t2) before
   relinking, then link left -> right -> t1.
- The second half is never longer than the first, so looping while
  right is enough.

Time:  O(n) - find the middle, reverse, merge: three linear passes
Space: O(1) - only pointers, everything is relinked in place
"""

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head):
        if not head or not head.next:
            return

        # 1. Find the middle
        slow, fast = head, head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Reverse the second half
        curr = slow.next
        slow.next = None

        prev = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Merge the two halves
        left, right = head, prev

        while right:
            t1 = left.next
            t2 = right.next

            left.next = right
            right.next = t1

            left = t1
            right = t2

        return head


# --- Solved example --------------------------------------------------------
# Input: head = 1 -> 2 -> 3 -> 4 -> 5
#
# 1. Middle: slow=1, fast=1
#      fast.next.next exists -> slow=2, fast=3
#      fast.next.next exists -> slow=3, fast=5
#      fast.next is None -> stop. slow = 3
# 2. Cut after 3:  first half 1 -> 2 -> 3,  second half 4 -> 5
#    Reverse second half: 5 -> 4
# 3. Merge (left = 1, right = 5):
#      t1=2, t2=4:  1 -> 5 -> 2,  left=2, right=4
#      t1=3, t2=None: 2 -> 4 -> 3, left=3, right=None, stop
#
# Output: 1 -> 5 -> 2 -> 4 -> 3
#
# Even length: 1 -> 2 -> 3 -> 4
#   slow stops at 2. First half 1 -> 2, second half 3 -> 4 reversed 4 -> 3.
#   Merge: 1 -> 4 -> 2 -> 3
#
# Output: 1 -> 4 -> 2 -> 3

if __name__ == "__main__":
    class ListNode:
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

    head = build([1, 2, 3, 4])
    s.reorderList(head)
    print(to_list(head))   # [1, 4, 2, 3]

    head = build([1, 2, 3, 4, 5])
    s.reorderList(head)
    print(to_list(head))   # [1, 5, 2, 4, 3]
