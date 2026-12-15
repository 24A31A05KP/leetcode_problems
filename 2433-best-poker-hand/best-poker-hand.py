class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if len(set(suits))==1:
            return "Flush"
        m=0
        for i in ranks:
            c=ranks.count(i)
            if c>m:
                m=c
        if m>=3:
            return "Three of a Kind"
        elif m==2:
            return "Pair"
        else:
            return "High Card"