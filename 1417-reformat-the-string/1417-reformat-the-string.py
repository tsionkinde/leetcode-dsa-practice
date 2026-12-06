class Solution:
    def reformat(self, s: str) -> str:
        letter=""
        nums=""
        res=""
        for i in s:
            if i.isalpha():
                letter+=i
            else:
                nums+=i
        if len(letter)-len(nums)==0 or len(letter)-len(nums)==-1 or len(letter)-len(nums)==1:
            for i in range(min(len(letter),len(nums))):
                if len(letter)>len(nums):
                    res+=letter[i]
                    res+=nums[i]
                elif len(letter)<len(nums):
                    res+=nums[i]
                    res+=letter[i]
                else:
                    res+=nums[i]
                    res+=letter[i]
            if len(letter)>len(nums):
                res+=letter[-1]
            elif len(letter)<len(nums):
                res+=nums[-1]        

        return res             
                    




        # for i in range(len(letter)):
        #     if len(letter)==0 or len(nums)==0:
        #         return ""
        #     else:     
        #         res+=letter[i]
        #         res+=nums[i]
         
        # return res   

        