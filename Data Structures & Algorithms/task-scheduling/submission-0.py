"""
input: array of chars (A - Z), int (n)
output: int (min number of CPU cycles to complete all tasks)
constraints: tasks.length: [1, 1000], n: [0, 100]
notices: n is the amount of processes that can be done before needing to cooldown (apart from completing a similar task)
when n = 0, output should just be the length of tasks
Questions
Is the array always sorted? -> I think?
Target time and space complexity? Why are we building this? O(n), O(1), respectively

Match:
Hash Map
Queue 

Plan
- Keep track of time or the program counter (set to 0)
- make a frequency list (list or hashmap)
- heapify freq list into maxheap
- iterate the queue and push the frequency and the time it can be used again
-

Examples:
["A"]


"""

import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n == 0:
            return len(tasks)
        freqMap = {}
        for task in tasks:
            freqMap[task] = 1 + freqMap.get(task, 0)
        freqList = []
        for key, value in freqMap.items():
            if value:
                freqList.append(value)

        maxHeap = []
        for value in freqList:
            maxHeap.append(-value)
        
        heapq.heapify(maxHeap)
        processed = deque()
        pc = 0
        while maxHeap or processed:
          
            pc += 1
            # processed.append((-currMax, pc + n))
            if not maxHeap:
                pc = processed[0][1]
            else:
                currMax = heapq.heappop(maxHeap)
                currMax += 1 # negated values for max heap
                if currMax:
                    processed.append((currMax, pc + n))
                    
            if processed and processed[0][1] == pc:
                heapq.heappush(maxHeap, processed.popleft()[0])

        return pc