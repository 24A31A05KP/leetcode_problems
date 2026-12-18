class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        return len(set(freq[i] for i in freq))==1