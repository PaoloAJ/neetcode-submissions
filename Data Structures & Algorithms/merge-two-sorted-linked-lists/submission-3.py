# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()

        if list1 and list2:
            if list1.val <= list2.val:
                dummy = list1
                list1 = list1.next
            else:
                dummy = list2
                list2 = list2.next
        else:
            if list1:
                dummy = list1
                list1 = list1.next
            elif list2:
                dummy = list2
                list2 = list2.next
            else:
                return None
        
        head = dummy

        while list1 or list2:
            # dummy = dummy.next
            if list1 and list2:
                if list1.val <= list2.val:
                    dummy.next = list1
                    list1 = list1.next
                else:
                    dummy.next = list2
                    list2 = list2.next
            elif list1:
                dummy.next = list1
                list1 = list1.next
            else:
                dummy.next = list2
                list2 = list2.next
            
            dummy = dummy.next
        
        return head


