"""
160. Intersection of Two Linked Lists  (Easy)
https://leetcode.com/problems/intersection-of-two-linked-lists/

Approach
--------
Two singly linked lists may merge into a shared tail. Return the first
shared NODE (the same object, not just an equal value), or None.
The lists can have different lengths, so walking them side by side never
lines up. Fix: let each pointer walk its own list, and when it falls off
the end, continue on the OTHER list's head.
- Pointer a starts at headA, pointer b at headB.
- If a reaches the end (None), move it to headB. Same for b to headA.
- Each pointer ends up walking lenA + lenB nodes in total, so the length
  difference cancels out and they meet at the intersection node.
- If the lists never meet, both pointers become None at the same moment,
  so a == b (both None) ends the loop and None is returned.
- Compare nodes with !=, not their values.

Time:  O(m + n) - each pointer walks both lists once
Space: O(1) - two pointers (a set of nodes would cost O(m))
"""

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


class Solution:
    def getIntersectionNode(self, headA, headB):
        a = headA
        b = headB

        while a != b:
            if a:
                a = a.next
            else:
                a = headB

            if b:
                b = b.next
            else:
                b = headA

        return a


# --- Solved example --------------------------------------------------------
# List A: 4 -> 1 -> 8 -> 4 -> 5          (length 5)
# List B: 5 -> 6 -> 1 -> 8 -> 4 -> 5     (length 6)
# The two lists share the tail 8 -> 4 -> 5 (the same nodes).
#
# Each step moves both pointers once:
# step 1: a=1(A),   b=6(B)
# step 2: a=8,      b=1(B)
# step 3: a=4,      b=8
# step 4: a=5,      b=4
# step 5: a=None,   b=5
# step 6: a=headB (5), b=None -> b=headA ... a jumps to B's head
#         (a moves to 5), b moves to None
# step 7: a=6(B),   b=headA (4)
# step 8: a=1(B),   b=1(A)
# step 9: a=8,      b=8   <- the same node, a == b, stop
#
# Output: the node with value 8
#
# No intersection: A = 2 -> 6 -> 4, B = 1 -> 5
# Each pointer walks 3 + 2 = 5 nodes, then both become None together.
#
# Output: None

if __name__ == "__main__":
    class ListNode:
        def __init__(self, x):
            self.val = x
            self.next = None

    def chain(values, tail=None):
        head = None
        for v in reversed(values):
            node = ListNode(v)
            node.next = head if head else tail
            head = node
        return head

    s = Solution()

    # Shared tail 8 -> 4 -> 5
    shared = chain([8, 4, 5])
    headA = chain([4, 1], shared)
    headB = chain([5, 6, 1], shared)
    print(s.getIntersectionNode(headA, headB).val)   # 8

    # No intersection
    headA = chain([2, 6, 4])
    headB = chain([1, 5])
    print(s.getIntersectionNode(headA, headB))       # None
