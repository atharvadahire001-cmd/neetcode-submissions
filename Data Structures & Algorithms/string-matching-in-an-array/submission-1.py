class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        L=[]
        for i in range(len(words)):
            for j in range(len(words)):
                if words[j] in words[i] and words[j]!=words[i]:
                    L.append(words[j])
        L=set(L)
        L=list(L)
        return L


        