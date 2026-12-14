class Solution:
    def freqAlphabets(self, s: str) -> str:
        code_dict = {
            str(i): chr(96 + i) for i in range(1, 27)
        }
        res = ""
        i = 0
        while i < len(s):
            if i + 2 < len(s) and s[i+2] == "#":
                res += code_dict[s[i:i+2]]
                i += 3
            else:
                res += code_dict[s[i]]
                i += 1
        return res