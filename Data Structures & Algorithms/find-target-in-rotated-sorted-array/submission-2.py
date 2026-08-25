"""
Restating questions
- Given a rotated sorted array => return the index of the target

Clarifying questions
- Will we ever be given an empty array?
- Will it always be sorted in ascending order?
- Are there any duplicate numbers?
- Is the target always in the array?
- What is the recommended/target time and space complexity?

Examples
[8, 9, 1, 2, 3, 4, 5, 6, 7], target = 5 => 6
[5, 1, 2, 3, 4]

Observations
- What can we conclude from a sorted array
 - Even after rotating, numbers are always in ascending order
 - We have to identify which "section" the target number is in within the array

Brainstorm
- Brute force
 - Iterate through the whole array to find the target O(n) time and constant space
- Binary search
 - Compare the target with l, r, and middle

"""

"""
Manual Debugger
[3,4,5,6,1,2], target = 1
left | right | middle
0        5       2
3        5       4
returns => 1

[3, 5, 6, 0, 1, 2], target = 4
left | right | middle
0        5       2


"""


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            if target == nums[middle]:
                return middle
            
            if nums[left] <= nums[middle]:
                if target > nums[middle] or target < nums[left]:
                    left = middle + 1
                else:
                    right = middle - 1
            else:
                if target < nums[middle] or target > nums[right]:
                    right = middle - 1
                else:
                    left = middle + 1
            
        return -1
        