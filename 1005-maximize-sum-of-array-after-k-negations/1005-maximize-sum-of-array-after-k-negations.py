class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        for i in range(len(nums)):
            if nums[i]<0 and k>0:
                nums[i]=-1*nums[i]
                k-=1
        if k%2==1:#when we end up negative number in the list before executing k times and if k is odd we will make the minimum of list negative and the list and return like if nums[2,4,5] but the left  k is odd we will make min(nums) which is 2 =-2 and return sum like making -2+4+5=7
            return sum(nums)-2*min(nums)    #sum(nums)=11-2(2)=7 the short hand representation of making the minimum number in a list and return num after making negative     
        return sum(nums)    
        