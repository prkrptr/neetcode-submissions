class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sums = {}

        for r in range(len(nums)):
            diff = target - nums[r]

            if diff in sums:
                return [sums[diff],r]
            else:
                sums[nums[r]] = r



            