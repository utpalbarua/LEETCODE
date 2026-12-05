class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        words = s.split()
        r = words[-1]

        return len(r)
        