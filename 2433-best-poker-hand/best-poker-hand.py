class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if len(set(suits))==1:
            return "Flush"
        freq={}
        m=0
        for i in ranks:
            freq[i]=freq.get(i,0)+1
            m=max(m,freq[i])
        if m>=3:
            return "Three of a Kind"
        elif m==2:
            return "Pair"
        else:
            return "High Card"