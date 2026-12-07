class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remainder = {}
        for i in range(len(nums)):
            if nums[i] in remainder.keys():
                return [remainder[nums[i]], i]
            else:
                remainder[target - nums[i]] = i
        return None