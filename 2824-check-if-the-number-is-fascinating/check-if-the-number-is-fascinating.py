class Solution:
    def isFascinating(self, n: int) -> bool:
        s=set()
        for j in str(n)+str(2*n)+str(3*n):
            if j in s or j=='0':
                return False
            s.add(j)
        print(s)
        return len(s)==9