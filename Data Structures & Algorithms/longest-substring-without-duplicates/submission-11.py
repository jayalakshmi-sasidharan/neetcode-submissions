class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = {}
        l = 0
        res = 0

        for r in range(len(s)):    # abcabc
            if s[r] in unique:
                l = max(unique[s[r]] + 1, l)
            unique[s[r]] = r
            res = max(res, r - l + 1)
        return res
        