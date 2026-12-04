class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1 = sorted(s1)
        l = 0
        r = l + len(s1)
        print(r)
        while r <= len(s2):
            temp = sorted(s2[l:r])
            if  temp == s1:
                return True
            l += 1
            r += 1
        
        return False
        