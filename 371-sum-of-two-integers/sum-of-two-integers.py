class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry=xor=0
        mask=0xFFFFFFFF
        MAX_INT=0x7FFFFFFF
        xor=(a^b)&mask
        carry=((a&b)<<1)&mask
        while carry:
            a=xor
            b=carry
            xor=(a^b)&mask
            carry=((a&b)<<1)&mask
        if xor>MAX_INT:
            xor=~(xor^mask)
        return xor