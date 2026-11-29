class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        
        intervals.sort(key = lambda x: x[1]) # sort by end vals, to greedily have farthest end reach

        last_end = intervals[0][1]

        for i in range(1, len(intervals)):
            if last_end > intervals[i][0]:
                count += 1
                print(last_end, intervals[i][0])
                last_end = min(last_end, intervals[i][1])
            else:
                last_end = max(last_end, intervals[i][1])
                        
        return count
