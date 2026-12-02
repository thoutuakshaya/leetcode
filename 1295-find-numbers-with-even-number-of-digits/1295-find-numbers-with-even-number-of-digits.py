class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for num in nums:
            one=0
            while num:
                num=num//10
                one+=1
            if one%2==0:
                count+=1
        return count

