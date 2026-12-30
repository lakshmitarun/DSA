class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        left=0
        right=0
        poss=True
        while left<len(start) or right<len(result):
            while left<len(start) and start[left]=="X":
                left+=1
            while right<len(result) and result[right]=="X":
                right+=1
            if left==len(start) or right==len(result):
                poss= left==len(start) and right==len(result)
                break
            if start[left]==result[right]:
                if start[left]=="L" and right<=left:
                    left+=1
                    right+=1
                elif start[left]=="R" and left<=right:
                    left+=1
                    right+=1
                else:
                    poss=False
                    break
            else:
                poss=False
                break
        return poss