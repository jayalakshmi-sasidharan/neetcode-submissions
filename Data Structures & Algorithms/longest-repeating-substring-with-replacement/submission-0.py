class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #XXYX k, 2, AXBY, AAABABB
        hashMap = defaultdict(int)
        res = 0

        l = 0
        for r in range(len(s)):
            hashMap[s[r]] = hashMap.get(s[r], 0) + 1
            if (r - l + 1) - max(hashMap.values()) > k :
                hashMap[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res





