"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

'''
Repeat the question
- Iterate through a linked list with a random pointer value and create a deep copy

Additional questions:
- Any duplicates?
- Can the pointers in the new list point to the original list?
- What space and time complexity are we aiming for? (O(n) for both)

Examples:

Brainstorm:
* Two pass solution
    - iterate once to build the "base" linked list (all the .next) and keep track of random value
    - keep track of pointers to nodes in a hashmap

'''

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        # dictionary to hold the (old, copy)
        copy_nodes = {}
        # making the copy head
        current = head
        while current:
            copy = Node(current.val)
            copy_nodes[current] = copy
            current = current.next
        
        current = head
        while current:
            copy = copy_nodes[current]
            if current.next:
                copy.next = copy_nodes[current.next]
            if current.random:
                copy.random = copy_nodes[current.random]
            
            current = current.next
        
        return copy_nodes[head]
        