class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        bucket = []
        for i in range(len(nums) + 1):
            bucket.append([])
        res = []

        for num in nums:
            frequency[num] = 1 + frequency.get(num, 0)
        
        for num, freq in frequency.items():
            bucket[freq].append(num)

        print(bucket)

        for i in range(len(bucket) - 1, -1, -1):
            if len(res) >= k:
                break

            if not bucket[i]:
                continue
            
            res.extend(bucket[i])


        return res