class Solution:
    def minPartitions(self, n: str) -> int:
        digits=[]
        for i in n:
            digits.append(int(i))
        return max(digits)    

        