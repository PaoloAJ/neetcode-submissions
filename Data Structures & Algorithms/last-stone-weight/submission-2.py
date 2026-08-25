class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i] # max heap

        heapq.heapify(stones)

        while len(stones) > 1:
            print(stones)
            if stones[0] == stones[1]:
                heapq.heappop(stones)
                heapq.heappop(stones)
            else:
                temp1 = heapq.heappop(stones)
                temp2 = heapq.heappop(stones)
                if temp1 != temp2:
                    heapq.heappush(stones, temp1 - temp2)

        if len(stones) == 0:
            return 0
            
        return abs(stones[0])