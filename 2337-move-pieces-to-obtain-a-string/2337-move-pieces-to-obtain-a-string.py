class Solution:
    def canChange(self, start: str, target: str) -> bool:
        left=0
        right=0
        poss=True
        while left<len(start) or right<len(target):
            while left<len(start) and start[left]=="_":
                left+=1
            while right<len(target) and target[right]=="_":
                right+=1
            if left==len(start) or right==len(target):
                poss=left==len(start) and right==len(target)
                break
            if start[left]==target[right]:
                if start[left]=="L" and right<=left:
                    left+=1
                    right+=1
                elif start[left]=="R" and left <=right:
                    left+=1
                    right+=1
                else:
                    poss=False
                    break
            else:
                poss=False
                break
        return poss