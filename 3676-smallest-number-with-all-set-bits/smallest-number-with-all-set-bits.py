class Solution:
    def smallestNumber(self, n: int) -> int:
        b=len(bin(n)[2:])
        return int("1"*b,2)