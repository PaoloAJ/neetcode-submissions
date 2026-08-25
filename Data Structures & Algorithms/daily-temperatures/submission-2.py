class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = []
        stack = [] # monotonic decreasing
        for i in range(len(temperatures) - 1, -1, -1):
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()

            if not stack:
                res.append(0)
                stack.append(i)
                continue 
                
            res.append(stack[-1] - i)
            print(stack[-1], " ", i)
            stack.append(i)
            

        res.reverse()
        return res
