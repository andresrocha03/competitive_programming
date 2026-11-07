#Problem: Given an array of meeting time intervals consisting of start and end times, find the minimum number of conference rooms required.
#Solution: Use a timeline approach to count maximum number of overlapping intervals

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals)==0:
            return 0
        first_meeting_time = min(intervals, key=lambda x: x.start).start
        last_meeting_time = max(intervals, key=lambda x: x.end).end
        starts = [0] * (last_meeting_time+1)
        ends = [0] * (last_meeting_time+1)

        for i in intervals:
            starts[i.start] += 1
            ends[i.end] += 1
        curr = 0
        res = 0
        for i in range(len(starts)):
            curr += starts[i]
            curr -= ends[i]
            res = max(res, curr)
        return res