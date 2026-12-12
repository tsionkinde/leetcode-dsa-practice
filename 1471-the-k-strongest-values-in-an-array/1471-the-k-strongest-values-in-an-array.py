class Solution:
    def getStrongest(self, arr: list[int], k: int) -> list[int]:
        arr.sort()
        n=len(arr)
        center=arr[(n-1)//2]
        
        arr.sort(key=lambda x:(abs(x - center), x), reverse=True)      
        return arr[:k]                  
        
        