class Solution:
    def expressiveWords(self, s: str, words: list[str]) -> int:
        count=0
        for word in words:
            left=0
            right=0
            vaild=True
            while left<len(s) and right<len(word):
                if s[left]!=word[right]:
                    vaild=False
                    break
                char=s[left]
                begin =left
                word_begin = right
                while left<len(s) and s[left]==char:
                    left+=1
                while right<len(word) and word[right]==char:
                    right+=1
                s_len=left-begin
                word_len=right-word_begin
                if word_len>s_len or word_len<s_len and s_len<3:
                    vaild=False
                    break
            if vaild and left==len(s) and right==len(word):
                count+=1
        return count