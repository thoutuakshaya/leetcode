class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best=nums[0]
        ans=nums[0]
        k=[]
        for left in range(1,len(nums)):
            best=max((best+nums[left]),nums[left])
            ans=max(ans,best)
        return ans