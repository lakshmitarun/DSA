class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        left=0
        right=0
        while left<len(str1) and right<len(str2):
            if str1[left]==str2[right] or chr(ord(str1[left])+1)==str2[right]or (str1[left] == "z" and str2[right] == "a") :
                right+=1
            left+=1
        if right==len(str2):
            return True
        else:
            return False