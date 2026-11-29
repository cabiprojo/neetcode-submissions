class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # iterate through intervals
        # if find interval whose end is greater than newInterval start, merge
        # in the case there's no overlapping interval, when find interval whose start is greater than end
        #   insert newInterval at the index before that interval
        # else newInterval goes at the end


        res = []


        for i in range(len(intervals)):
            # newInterval is completely less than current intervals
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]

            # newInterval is completely more than current interval
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])

            # overlap, merge
            else:
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])

        res.append(newInterval)
        return res