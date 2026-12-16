class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        i,d,result=0,len(s),[]
        for j in s:
            if j=='I':
                result.append(i)
                i+=1
            else:
                result.append(d)
                d-=1
        result.append(i)
        return result