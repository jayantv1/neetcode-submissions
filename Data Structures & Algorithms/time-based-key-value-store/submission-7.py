from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time:
            return ""

        left = 0
        values = self.time[key]
        right = len(values) - 1

        res = ""

        while left <= right:
            mid = (left + right) // 2

            if values[mid][0] <= timestamp:
                res = values[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        
        return res
