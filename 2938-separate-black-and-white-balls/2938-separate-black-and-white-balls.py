class Solution:
    def minimumSteps(self, s: str) -> int:
        left=0
        count=0
        counter=0
        while left<len(s):
            if s[left]=="1":
                count+=1
            elif s[left]=="0":
                counter+=count
            left+=1
        return counter