class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        freq={}
        total=0
        for i in str(n):
            freq[int(i)]=freq.get(int(i),0)+1
        for i in freq:
            total+=i*freq[i]
        return total