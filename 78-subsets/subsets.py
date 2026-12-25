class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        result=[]
        for mask in range(1<<n):
            current=[]
            for i in range(n):
                if mask&(1<<i):
                    current.append(nums[i])
            result.append(current)
        return result