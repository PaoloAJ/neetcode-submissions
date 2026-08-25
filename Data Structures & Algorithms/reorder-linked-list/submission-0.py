# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # finding the middle
        if not head or not head.next or not head.next.next:
            return

        slow = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        previous = None

        # print("Starting middle: ", slow.val)
        # reverse
        while slow:
            temp = slow.next
            slow.next = previous
            previous = slow
            slow = temp
        
        # while previous:
        #     print(previous.val)
        #     previous = previous.next
        # merging the two halves
        first, second = head, previous
        while first and second:
            temp1, temp2 = first.next, second.next
            if second.next is None:
                break
            first.next = second
            second.next = temp1
            first, second = temp1, temp2


'''
- find the middle of the list (slow & fast)
- "split" the list
- reverse the second half
- iterate through the first half and change next pointer to the second half
'''