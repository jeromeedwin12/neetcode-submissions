class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        word_array = s.strip().split()
        last = word_array[-1]

        return len(last)