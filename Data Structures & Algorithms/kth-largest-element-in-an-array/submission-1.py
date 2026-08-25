'''
Understanding
- We are returning the kth largest element from a given list of nums

Data Structure
- Max Heap

Questions
- Should we expected an empty list? -> No
- Will there be strictly numbers in the list? -> Yes
- Any negative values? -> Yes
- Any repeated values?
- Why are we building this? Prioritize time or space complexity?

Brainstorm
- Brute Force | Time: O(n^2) | Space: O(k)
    - Iterate k amount of times to find the kth largest number
    - Keep track of the largest number for the ith iteration

- Max Heap | Time: O(n) | Space: O(n)
    - negate values cuz it's python
    - heapify the list
    - pop from the list k amount of times and return the top
'''


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        negatedvalues = [-num for num in nums]
        heapq.heapify(negatedvalues)
        while k > 1:
            heapq.heappop(negatedvalues)
            k -= 1
        return -negatedvalues[0]



