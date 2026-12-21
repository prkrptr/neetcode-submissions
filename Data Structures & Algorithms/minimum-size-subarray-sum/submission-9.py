class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        num_sum = 0
        min_size = float('inf')
        for r in range(len(nums)):
            num_sum += nums[r]

            while num_sum >= target:
                min_size = min(min_size, r-l+1)
                num_sum -= nums[l]
                l+=1
            
        return 0 if min_size == float('inf') else min_size
        
