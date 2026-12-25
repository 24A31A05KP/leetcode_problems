class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        flip=start^goal
        c=0
        while flip:
            flip=flip&(flip-1)
            c+=1
        return c