# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

"""
Understanding
input: two linked lists (non-empty)
output: sum of two as a linked list (still in reverse)

constraints: non-empty, positive node values
questions: will the length of both lists always be the same? -> probably not
target time and space complexity? -> O(n), O(1) respectively

Match
- Two Pointers 
- Brute Force | O(n) time and space
    - Iterate through each list, add it to another
    - Create a new node for each one

Plan
- Two Pointer (starting at root for both lists)
- Always modify the first list
    - If both exists:
        - append the sum to the output list
    - Else
        - make the last node of shorter list point to next node in next list

"""

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = l1
        curr = dummy
        carry = 0
        while l1 and l2:
            twoSum = l1.val + l2.val + carry
            carry = twoSum // 10
            l1.val = twoSum % 10
            curr = l1
            l1 = l1.next
            l2 = l2.next

        if l2:
            curr.next = l2
            l1 = l2

        while l1 and carry:
            total = l1.val + carry
            carry = total // 10
            l1.val = total % 10
            curr = l1
            l1 = l1.next
        
        if carry:
            curr.next = ListNode(carry)
            
        return dummy.next


        