class Solution:
    def divide(self,num):
        n=num
        while n>0:
            if (n%10)==0 or num%(n%10)!=0:
                return False
            n//=10
        return True
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res=[]
        for i in range(left,right+1):
            if self.divide(i):
                res.append(i)
        return res