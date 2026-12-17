class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        ans=[0]*num_people
        count=0
        while candies>0:
            for i in range(num_people):
                count+=1
                if candies<count:
                    ans[i]+=candies
                    candies=0
                    break
                else:
                    candies-=count
                    ans[i]+=count
        return ans