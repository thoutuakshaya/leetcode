class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
        end=len(s)-1
        for start in range(len(s)):
            if s[start]==s[end]:
                return start
            start+=1
            end-=1
        return -1