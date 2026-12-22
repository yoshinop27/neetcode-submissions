"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = []
        res = 0
        intervals.sort(key=lambda x: (x.start, -x.end))
        for room in intervals:
            s = room.start
            e = room.end
            # remove all uneccessary conference rooms
            while rooms and rooms[0] <= s:
                heapq.heappop(rooms)
            heapq.heappush(rooms, e)
            res = max(res, len(rooms))
        return res
       
        

            
