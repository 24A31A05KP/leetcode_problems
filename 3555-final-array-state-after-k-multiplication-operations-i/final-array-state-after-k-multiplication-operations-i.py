class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        while k:
            min=0
            for i in range(1,len(nums)):
                if nums[min]>nums[i]:
                    min=i
            nums[min]*=multiplier
            k-=1
        return nums