class Solution:
    def firstUniqChar(self, s: str) -> int:
        d={}
        for ele in s:
            d[ele]=d.get(ele,0)+1 
        for i in range(len(s)):
            if d[s[i]]==1:
                return i
        return -1            