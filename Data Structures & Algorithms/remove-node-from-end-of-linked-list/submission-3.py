# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #first pass
        length = 0
        pass1 = head
        while pass1:
            pass1 = pass1.next
            length += 1

        pass2 = head
        target_node = length - n
        # base case
        if target_node == 0:
            return pass2.next

        for i in range(target_node - 1): # node before the target node
            pass2 = pass2.next
        
        temp = pass2.next.next
        del pass2.next
        pass2.next = temp
        return head


        

