'''
Given:
- You are given an array of length n which was originally sorted in ascending order.
- It has now been rotated between 1 and n times.
- Rotation: moving elements x times to the right like a cycle
- All elements in sorted are unique (no duplicates of nums[i])

Examples:
[3,4,5,6,1,2] if it was rotated 4 times.
[1,2,3,4,5,6] if it was rotated 6 times. (Produces original array)

[1,2,3,4,5,6,7,8]
[2,3,4,5,6,1]
[3,4,5,6,7,1,2]

Constraints:
* 1 <= nums.length <= 1000 (not given an empty array)
* -1000 <= nums[i] <= 1000

Objective:
- Assuming all elements in the rotated sorted array nums are unique, return the minimum element of this array
- runs in O(log n) -> binary search (divide and conquer)

Brainstorm:
- brute force: iterate through whole array and keep tracking of minimum number
- get the first and last index then compare them
    - min(index) = the left boundary (so either the middle of the array or the beginning)
    - search within the first or second half and continue the process

Examples:
[7, 1, 2, 3, 4, 5, 6]
[5, 6, 7, 1, 2, 3, 4]
'''

class Solution:
    def findMin(self, nums: List[int]) -> int:     

        result = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]:
                result = nums[l] if nums[l] < result else result
                break
            
            middle = (l + r) // 2
            result = nums[middle] if nums[middle] < result else result
            if nums[middle] >= nums[l]:
                l = middle + 1
            else:
                r = middle - 1

        return result
