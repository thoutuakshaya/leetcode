class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        k=float('-inf')
      
        for i in range (len(accounts)):
            s=0
            for j in accounts[i] :
                s+=j
            if s>k:
                k=s

        return k