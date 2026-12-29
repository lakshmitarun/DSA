class Solution:
    def minimumLength(self, s: str) -> int:
        s=list(s)
        left=0
        right=len(s)-1
        while left< right:
            if s[left]!=s[right]:
                break
            char=s[left]
            while left<=right and s[left]==char:
                left+=1
            while left<=right and s[right]==char:
                right-=1
        return right-left+1     