"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        idea: go through each start and end time chronologically
                each start is an addition to num of active rooms
                each end is a decrement to num of active rooms
                return the max active rooms throughout the timeline
        '''

        start = []
        end = []

        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)

        start.sort()
        end.sort()

        s, e = 0, 0
        maxCount = 0
        count = 0

        while s < len(start):
            if start[s] < end[e]:
                count += 1
                s += 1
            else:
                count -= 1
                e += 1
            maxCount = max(count, maxCount)

        return maxCount

