class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        a,c=0,0
        min_i,mini_a=float('inf'),float('inf')
        for i in nums:
            a+=i
        for i in range(len(nums)):
            c+=nums[i]
            a-=nums[i]
            b=(a//(len(nums)-i-1)) if i!=len(nums)-1 else 0
            avg=abs((c//(i+1))-b)
            if avg<mini_a:
                mini_a=avg
                mini_i=i
        return mini_i