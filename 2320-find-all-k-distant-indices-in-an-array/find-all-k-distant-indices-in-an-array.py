class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        list1=[]
        result=[]
        for i in range(len(nums)):
            if nums[i]==key:
                list1.append(i)
        for i in range(len(nums)):
            for j in range(len(list1)):
                if abs(i-list1[j])<=k:
                    result.append(i)
                    break
        return result