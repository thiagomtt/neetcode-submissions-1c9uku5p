class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []

        intervals.sort(key=lambda x: x[0])

        res.append(intervals[0])
        last_end = intervals[0][1]

        for i in range(1, len(intervals)):
            cur_interval = intervals[i]
            # overlap
            if cur_interval[0] <= last_end:
                last_end = max(last_end, cur_interval[1])
                res[-1][1] = last_end
            else:
                res.append(cur_interval)
                last_end = cur_interval[1]
        
        return res