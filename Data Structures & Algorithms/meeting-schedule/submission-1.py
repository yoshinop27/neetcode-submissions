"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        prev_e = float('-inf')
        intervals.sort(key = lambda i: i.start)
        for inter in intervals:  
            cur_s, cur_e = inter.start, inter.end
            if cur_s < prev_e:
                return False
            prev_e = cur_e
        return True