class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        left=0
        right=0
        arr=""
        while left<len(s):
            if right<len(spaces) and left==spaces[right]:
                arr+=" "
                right+=1
            arr+=s[left]
            left+=1
        return arr