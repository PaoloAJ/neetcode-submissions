"""
Understanding
input: array of ints (len = n + 1)
output: int (duplicate number)
constraints: numbers > 0, length of the array > 1, can repeat more than 2 times, 
each int appears exactly once except for the duplicate
notices: values cannot exceed the length of the list, array is not sorted

target time and space complexity: O(n), O(1) - time and space, respectively

Match:
- Nested for loop (brute force) -> O(n^2)
- Dictionary -> O(n) space
- Bit manipulation

Plan
- Iterate through the list
    - Convert the current number into it's corresponding index because values inside are not greater than n -1
    - If we see a negative number
        - Return abs value

"""
# [1,2,3,2,2] -> [-1, -2, ]

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if nums[abs(nums[i]) - 1] < 0:
                return abs(nums[i])
            nums[abs(nums[i]) - 1] *= -1


        return 0