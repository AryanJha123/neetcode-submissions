# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        last = head
        if last.next is None:
            return
        while last.next.next is not None:
            last = last.next
        l = last.next
        last.next = None
        l.next = head.next
        head.next = l
        if head.next.next is not None:
            self.reorderList(head.next.next)