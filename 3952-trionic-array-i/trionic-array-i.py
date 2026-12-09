class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        l=[]
        for i in range(1,len(nums)):
            if nums[i-1]<nums[i]:
                step='i'
            elif nums[i-1]>nums[i]:
                step='d'
            else:
                return False
            if not l or l[-1]!=step:
                l.append(step)
        return l==['i','d','i']