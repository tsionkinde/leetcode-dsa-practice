class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        
        for i in range(len(nums)):
            if nums[i]!=max(nums) and 2*nums[i]>max(nums):
                return -1
        
        return nums.index(max(nums))


        