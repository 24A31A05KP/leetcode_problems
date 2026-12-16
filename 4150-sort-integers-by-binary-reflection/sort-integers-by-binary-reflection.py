class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        res=[]
        for i in nums:
            res.append((int(bin(i)[2:][::-1],2),i))
        res.sort()
        return [j for i,j in res]