class Solution:
    def minimumChairs(self, s: str) -> int:
        chair=c=0
        for i in s:
            if i=='E':
                c+=1
            else:
                c-=1
            chair=max(chair,c)
        return chair