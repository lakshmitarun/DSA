class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        s=list(s)
        t=list(t)
        left=0
        right=0
        while left<len(s) and right<len(t):
            if s[left]==t[right]:
                right+=1
            left+=1
        ans=(len(t)-right)
        return ans