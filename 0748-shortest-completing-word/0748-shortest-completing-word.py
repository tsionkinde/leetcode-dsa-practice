
class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        required = {}
        for char in licensePlate.lower():
            if char.isalpha():
                if char in required:
                    required[char] += 1
                else:
                    required[char] = 1
        answer = ""        
        for word in words:
            if answer != "" and len(word) >= len(answer):
                continue
            count = {}           
            for char in word:
                if char in count:
                    count[char] += 1
                else:
                    count[char] = 1
            
            valid = True
            for char in required:
                if count.get(char, 0) < required[char]:
                    valid = False
                    break
            if valid:
                answer = word

        return answer

        