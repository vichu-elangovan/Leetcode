"""
328. Odd Even Linked List  (Medium)
https://leetcode.com/problems/odd-even-linked-list/

Approach
--------
Group all nodes at ODD positions first, then all nodes at EVEN positions,
keeping the original order inside each group (positions, not values).
- Two pointers: odd starts at the first node, even at the second.
  Remember evenHead, the start of the even list.
- Each round, hop both pointers two nodes ahead by relinking:
    odd.next = even.next   (skip the even node)
    odd = odd.next
    even.next = odd.next   (skip the odd node; uses the NEW odd)
    even = even.next
- Loop while even and even.next exist (there is still an odd node to reach).
- At the end, attach the even list after the odd one: odd.next = evenHead.
- No cycle: the last even node's next is None by then.
- Lists of 0 or 1 nodes are returned as they are.

Time:  O(n) - one pass
Space: O(1) - only pointers, nodes are relinked in place
"""

# Definition for singly-linked list (provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def oddEvenList(self, head):
        if not head or not head.next:
            return head

        odd = head
        even = head.next
        evenHead = even

        while even and even.next:
            odd.next = even.next
            odd = odd.next

            even.next = odd.next
            even = even.next

        odd.next = evenHead

        return head


# --- Solved example --------------------------------------------------------
# Input: head = 1 -> 2 -> 3 -> 4 -> 5
# odd = 1, even = 2, evenHead = 2
#
# Round 1: even=2 and even.next=3 exist
#   odd.next = 3, odd = 3
#   even.next = 4, even = 4
#   odd list: 1 -> 3        even list: 2 -> 4
# Round 2: even=4 and even.next=5 exist
#   odd.next = 5, odd = 5
#   even.next = None (odd.next), even = None
#   odd list: 1 -> 3 -> 5   even list: 2 -> 4
# even is None, stop.
# odd.next = evenHead (2)
#
# Output: 1 -> 3 -> 5 -> 2 -> 4
#
# Even length: 1 -> 2 -> 3 -> 4
#   Round 1: odd.next=3, odd=3; even.next=4, even=4.
#   even.next is None, stop. odd.next = 2.
#
# Output: 1 -> 3 -> 2 -> 4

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
    print(to_list(s.oddEvenList(build([1, 2, 3, 4, 5]))))        # [1, 3, 5, 2, 4]
    print(to_list(s.oddEvenList(build([2, 1, 3, 5, 6, 4, 7]))))  # [2, 3, 6, 7, 1, 5, 4]
    print(to_list(s.oddEvenList(build([1, 2, 3, 4]))))           # [1, 3, 2, 4]
