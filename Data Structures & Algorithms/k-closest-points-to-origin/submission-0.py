"""
Reading the question
- Return k closet points to the origin (0, 0)
- Distance between two points = √((x1-x2)^2 + (y1-y2)^2) => √((x)^2 + (y)^2), (o = 0,0)
- Points can be returned in any order

Clarifying questions
- If we had the points 0,2 and 2,0, but k is 1, does it matter which one we return?
- Will we ever have a scenario with no points?
- Will k ever be bigger than the amount of points?
- Target time and space complexity?
- Is the list sorted?

Examples
- [[1,2], [0,2], [2,1], [1,1], k = 2]

Brainstorm
- Brute force
 - Sort through the list (nlogn)
- Heap
 - Iterate through the array
 - Calculate the distance for each point
 - Add to min-heap
 - Append the top to result
"""

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        res = []

        for x, y in points:
            distance = ((x ** 2) + (y ** 2)) ** 0.5 
            minHeap.append([distance, x, y])

        heapq.heapify(minHeap)
        while k > 0:
            distance, x, y = heapq.heappop(minHeap)
            res.append([x, y])
            k -= 1

        return res