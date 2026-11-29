class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        b5=0
        b10=0
        for i in bills:
            if i==5:
                b5+=1
            elif i==10:
                if b5==0:
                    return False
                b5-=1
                b10+=1
            else:
                if b10>0 and b5>0:
                    b10-=1
                    b5-=1
                elif b5>=3:
                    b5-=3
                else:
                    return False
        return True