class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n=len(hamsters)
        li=list(hamsters)
        ans=0
        for i in range(n):
            if li[i]=='H':
                if i>0 and li[i-1]=='B':
                    continue
                
                elif i+1<n and li[i+1]=='.':
                    li[i+1]='B'
                    ans+=1
                elif i>0 and li[i-1]=='.':
                    li[i-1]='B'
                    ans+=1
                else:
                    return -1
        return ans