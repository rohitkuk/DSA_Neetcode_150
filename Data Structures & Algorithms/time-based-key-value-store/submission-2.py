class TimeMap:
    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hashmap.keys():
            self.hashmap[key] = [(timestamp, value)]
        else:
            self.hashmap[key].append((timestamp, value))
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap: return ""
        res = ""
        pairs = self.hashmap[key]
        l = 0
        r = len(pairs)-1
        
        while l<=r:
            mid = (l+r)//2
            if pairs[mid][0] <= timestamp:
                res = pairs[mid][1]
                l = mid+1
            else:
                r = mid -1
        return res

        
