class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        k=[]
      
        for i in range (len(accounts)):
            s=0
            for j in accounts[i] :
                s+=j
            k.append (s)

        return max(k)