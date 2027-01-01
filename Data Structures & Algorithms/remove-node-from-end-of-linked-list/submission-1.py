# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        x = head
        l = 1
        while x.next is not None:
            x = x.next
            l += 1
        x = head
        if (l - n - 1) >= 0:
            for i in range(l - n - 1):
                x = x.next
            x.next = x.next.next
            return head
        else:
            return x.next