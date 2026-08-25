'''
Given:
- You are given an integer array heights where heights[i] represents the height of the ith bar
- You may choose any two bars to form a container. Return the maximum amount of water a container can store.
- list is not sorted (arbitrary heights)
- length of list >= 2
- height values are whole numbers

Examples:
height = [1,7,2,5,4,7,3,6] -> 36 
height = [2,2,2] -> 4
height = [1,7,2,5,4,7,3,6,7]  -> 49

height = [1, 7, 6, 7, 6, 6, 6, 2]

Observations:
* area = distance between two highest bars * the min(highest bars)
* output = (min(2 highest bars)) * the distance(2 highest bars)
* never looking backwards, always forwards

When to pick the highest bars?

Brainstorm:
- nested for loop and calculate the area of each bound
- dynamic sliding window
'''

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        leftP = 0
        rightP = len(heights) - 1
        res = 0
        while leftP < rightP:
            smallest = leftP if heights[leftP] < heights[rightP] else rightP 
            temp = (rightP - leftP) * heights[smallest]
            res = temp if temp > res else res
            if heights[leftP] < heights[rightP]:
                leftP += 1
            else:
                rightP -= 1

        return res

