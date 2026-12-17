class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        sentence1=sentence1.split()
        sentence2=sentence2.split()
        left=0
        right=0
        while left<len(sentence1) and right<len(sentence2):
            if sentence1[left]==sentence2[right]:
                left+=1
                right+=1
            else:
                break
        end1=len(sentence1)-1
        end2=len(sentence2)-1
        while end1>=left and end2>=right:
            if sentence1[end1]==sentence2[end2]:
                end1-=1
                end2-=1
            else:
                break
        if end1<left or end2<right:
            return True
        else:
            return False 