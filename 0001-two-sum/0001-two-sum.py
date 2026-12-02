class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        k={}
        for i in range(len(nums)):
            if target-nums[i] in k:
                return [i,k[target-nums[i]]]
            k[nums[i]]=i