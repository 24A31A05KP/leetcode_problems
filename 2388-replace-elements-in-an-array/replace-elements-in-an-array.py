class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        freq={}
        for i in range(len(nums)):
            freq[nums[i]]=i
        for i in range(len(operations)):
            a,b=operations[i]
            idx=freq[a]
            nums[idx]=b
            freq[b]=idx
            del freq[a]
        return nums