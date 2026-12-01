class TimeMap:

    def __init__(self):
        self.m = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.m:
            self.m[key] = []
        self.m[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.m:
            return ""
        
        val = self.m.get(key, [])
        res = ""
        l = 0
        r = len(val) - 1

        while l <= r:
            mid = (l + r)//2

            if val[mid][1] == timestamp:
                return val[mid][0]
            elif val[mid][1] > timestamp:
                r = mid - 1
            else:
                res = val[mid][0]
                l = mid + 1
        
        return res






