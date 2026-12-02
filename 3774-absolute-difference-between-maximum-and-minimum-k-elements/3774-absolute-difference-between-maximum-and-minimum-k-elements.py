class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        n=len(nums)
        maxx=sum(nums[n-k:])
        minn=sum(nums[:k])
        return maxx-minn
        