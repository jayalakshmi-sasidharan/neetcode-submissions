class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts1 = [0] * 26
        counts2 = [0] * 26

        if len(s1) > len(s2):
            return False

        for s in s1:
            counts1[ord(s) - ord('a')] += 1
        for i in range(len(s1)):
            counts2[ord(s2[i]) - ord('a')] += 1

        l = 0
        r = len(s1)
        while r <= len(s2):
            if counts1 == counts2:
                return True
            if r == len(s2):
                break
            
            counts2[ord(s2[l]) - ord('a')] -= 1
            counts2[ord(s2[r]) - ord('a')] += 1
            l += 1
            r += 1
        return False