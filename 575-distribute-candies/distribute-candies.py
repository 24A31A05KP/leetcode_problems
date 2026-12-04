class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        n=len(candyType)//2
        l=len(set(candyType))
        return n if l>n else l