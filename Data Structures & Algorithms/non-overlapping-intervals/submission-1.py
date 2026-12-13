class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort the intervals -> 
            # dont remove candidates that have no overlap
                # remove candidates with overlap
                    # link interval -> connects to multiple intervals (remove link intervals)
        intervals.sort()
        start = len(intervals)
        # return the amount of intervals removed
        i = 0
        while i < len(intervals) - 1:
            _, cur_e = intervals[i]
            next_s, next_e = intervals[i+1]
            if next_s < cur_e:
                if cur_e > next_e:
                    intervals.pop(i)
                else:
                    intervals.pop(i+1)
            else:
                i += 1
        return start - len(intervals)
            

                
  
