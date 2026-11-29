class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort the intervals
        intervals = sorted(intervals)

        res = [intervals[0]] # have the first interval by default for comparison

        # iterate through sorted intervals
        # overlap if curr interval start is less than res[-1] end, merge
        # if no overlap, append curr interval to res
        # compare to res[-1]
        for i in range(1, len(intervals)):
            # no overlap
            if intervals[i][0] > res[-1][1]:
                res.append(intervals[i])

            # overlap
            else:
                res[-1][0] = min(res[-1][0], intervals[i][0])
                res[-1][1] = max(res[-1][1], intervals[i][1])

        return res