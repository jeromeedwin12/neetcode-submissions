class Solution:
    def scoreOfString(self, s: str) -> int:
        first = ord(s[0])
        second = 0
        answer = 0
        for ind in range(len(s)-1):
            second = ord(s[ind+1])
            answer += abs(first - second)
            first = second
        
        return answer