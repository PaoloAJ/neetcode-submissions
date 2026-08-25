'''
Given an array of nums -> output where output[i] is the product of all the elements of nums except nums[i]

Clarifying questions:
- What would an optimal solution look like in terms of space and time complexity?
    - O(n) space and time complexity
- Would we ever be given an empty list?
    - No
- How big do the numbers get?
    - Guranteed to fit in a 32-bit integer
- Are the array of nums sorted?

Examples:
[1, 2, 4, 6]
[3, 2]
[7,9,8,2,3]

Brainstorm:
- Naive solution: nested for loop that finds the product of the entire list except i
- Find the product of the entire list (total_product)
    - for i in range(len(nums)):
        if nums[i] == 0:
            output[i] == 0
        output[i] = total_product // nums[i]
- Hashmap 

'''
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_product, zero_count = 1, 0
        for i in range(len(nums)):
            if nums[i] == 0:
                zero_count += 1
            else:
                total_product *= nums[i]
        # print(total_product)
       
        output = [0] * len(nums)
        if zero_count > 1:
            return output
        for i in range(len(nums)):
            if zero_count:
                if not nums[i]:
                    output[i] = total_product
                else:
                    output[i] = 0
            else:
                output[i] = total_product // nums[i]

        return output
        