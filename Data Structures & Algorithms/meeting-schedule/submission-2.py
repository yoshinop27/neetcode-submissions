"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from collections import defaultdict
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        keytimes = defaultdict(int)
        for course in intervals:
            keytimes[course.start] += 1
            keytimes[course.end] -= 1
        count = 0
        for time in sorted(keytimes.keys()):
            count += keytimes[time]
            if count > 1:
                return False
        return True