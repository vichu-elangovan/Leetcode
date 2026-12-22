"""
148. Sort List  (Medium)
https://leetcode.com/problems/sort-list/

Approach
--------
Sort a linked list in O(n log n) time with merge sort.
- Base case: an empty list or a single node is already sorted.
- Find the middle with slow and fast pointers (fast moves two steps,
  slow one). Keep prev, the node just before slow.
- Split the list in two: prev.next = None. Without this cut, the left
  half would still be linked to the right half.
- Recursively sort the left half (head) and the right half (slow).
- Merge the two sorted halves with the standard "merge two sorted lists"
  routine, using a dummy node to avoid special cases for the head.
- Linked lists suit merge sort: merging needs no extra array.

Time:  O(n log n) - log n levels of splitting, O(n) merge work per level
Space: O(log n) - recursion stack (O(1) needs a bottom-up version)
"""

# Definition for singly-linked list (provided by LeetCode).
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):
    def sortList(self, head):
        if not head or not head.next:
            return head

        slow = head
        fast = head
        prev = None

        # Find the middle
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Split into two halves
        prev.next = None

        left = self.sortList(head)     # sort the left half
        right = self.sortList(slow)    # sort the right half

        return self.mergeTwoLists(left, right)

    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        cur = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                cur.next = list1
                list1 = list1.next
            else:
                cur.next = list2
                list2 = list2.next

            cur = cur.next

        cur.next = list1 if list1 else list2

        return dummy.next


# --- Solved example --------------------------------------------------------
# Input: head = 4 -> 2 -> 1 -> 3
#
# Find the middle:
#   start:  slow=4, fast=4
#   step 1: prev=4, slow=2, fast=1
#   step 2: prev=2, slow=1, fast=None (stop)
# Split at prev (node 2):  4 -> 2   and   1 -> 3
#
# Sort left  (4 -> 2): split into 4 and 2, merge -> 2 -> 4
# Sort right (1 -> 3): split into 1 and 3, merge -> 1 -> 3
#
# Merge 2 -> 4 with 1 -> 3:
#   1 <= 2? take 1.  2 vs 3: take 2.  4 vs 3: take 3.  then 4.
#
# Output: 1 -> 2 -> 3 -> 4
