class Solution:
    def countKeyChanges(self, s: str) -> int:
        new=""
        count=0
        for i in s:
            new+=i.lower()
        for j in range(len(new)-1):
            if new[j]!=new[j+1]:
                count+=1
        return count            


        