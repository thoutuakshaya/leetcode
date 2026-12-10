class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        mp = {}

        for i, num in enumerate(nums):
            mp[num] = i

        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            mp[new] = idx
            del mp[old]

        return nums