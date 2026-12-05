class Solution:
    def minWindow(self, s: str, t: str) -> str:
        S = len(s)
        T = len(t)

        if S < T or t == "":
            return ""
        tMap = {}
        for ch in t:
            tMap[ch] = tMap.get(ch, 0) + 1
        have = 0
        need = len(tMap)
        windows = {}
        l , r = 0 , 0
        start_index = -1
        min_width = float("inf")
        while r < S:
            windows[s[r]] = windows.get(s[r], 0) + 1
            if s[r] in tMap and tMap[s[r]] == windows[s[r]]:
                have += 1
            while have == need:
                if min_width > r - l + 1:
                    min_width = r - l + 1
                    start_index = l
                windows[s[l]] -= 1
                if s[l] in tMap and windows[s[l]] < tMap[s[l]]:
                    have -= 1
                l += 1
            r += 1
        
        if min_width == float("inf"):
            return ""
        return s[start_index: start_index+min_width]
            



        