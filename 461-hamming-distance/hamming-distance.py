class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        t=x^y
        c=0
        while t:
            t=t&(t-1)
            c+=1
        return c