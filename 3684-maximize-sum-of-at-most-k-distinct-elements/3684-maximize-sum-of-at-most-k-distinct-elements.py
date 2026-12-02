class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        nums.sort(reverse=True)
        unique=[]

        for i in nums:
            if i not in unique:
                unique.append(i)
        n=len(unique)        
        return unique[:k]        
        