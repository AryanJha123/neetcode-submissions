# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        list3 = ListNode()
        list3.val = 101
        head = list3
        while list1 is not None or list2 is not None:
            if list1 is not None and list2 is not None:
                if list1.val < list2.val:
                    x = list1
                    list1 = x.next
                    x.next = None
                    list3.next = x
                    list3 = list3.next
                else:
                    x = list2
                    list2 = x.next
                    x.next = None
                    list3.next = x
                    list3 = list3.next
            elif list1 is not None:
                list3.next = list1
                list1 = None
            elif list2 is not None:
                list3.next = list2
                list2 = None
        return head.next