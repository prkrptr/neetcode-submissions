class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_arr = {}
        res = []
        for r in range(len(nums)):
            difference = target - nums[r]

            if difference not in num_arr:
                num_arr[nums[r]] = r
            
            if difference in num_arr:
                res = [num_arr[difference],r]
            
            
        return res
